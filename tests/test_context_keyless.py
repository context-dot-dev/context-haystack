# SPDX-FileCopyrightText: 2026-present Context.dev
#
# SPDX-License-Identifier: Apache-2.0

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from haystack.core.serialization import component_from_dict, component_to_dict

from haystack_integrations.components.fetchers.context import ContextCrawler, ContextFetcher
from haystack_integrations.components.websearch.context import ContextWebSearch
from haystack_integrations.context._client import (
    DEFAULT_API_KEY,
    ContextError,
    keyless_scrape_body,
    keyless_scrape_result,
)

SCRAPE_RESPONSE = {
    "url": "https://example.com/",
    "markdown": {"requested": True, "success": True, "data": "# Example Domain"},
    "metadata": {"title": "Example Domain"},
    "cache_metadata": {"status": "miss", "age_ms": 0},
    "isPartial": False,
}


@pytest.fixture(autouse=True)
def no_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CONTEXT_DEV_API_KEY", raising=False)
    monkeypatch.delenv("CONTEXT_API_KEY", raising=False)


def _response(payload: dict) -> MagicMock:
    response = MagicMock()
    response.json.return_value = payload
    return response


def test_default_api_key_is_optional() -> None:
    assert DEFAULT_API_KEY.resolve_value() is None
    assert ContextWebSearch().api_key.resolve_value() is None


def test_context_dev_api_key_is_preferred(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CONTEXT_DEV_API_KEY", "context-dev-key")
    monkeypatch.setenv("CONTEXT_API_KEY", "legacy-key")

    assert ContextFetcher().api_key.resolve_value() == "context-dev-key"


def test_context_api_key_is_still_read(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CONTEXT_API_KEY", "legacy-key")

    assert ContextFetcher().api_key.resolve_value() == "legacy-key"


def test_keyless_components_serialize_without_a_key() -> None:
    websearch = ContextWebSearch(top_k=5)

    data = component_to_dict(websearch, name="websearch")
    restored = component_from_dict(ContextWebSearch, data, name="websearch")

    assert data["init_parameters"]["api_key"] == {
        "type": "env_var",
        "env_vars": ["CONTEXT_DEV_API_KEY", "CONTEXT_API_KEY"],
        "strict": False,
    }
    assert restored.api_key.resolve_value() is None


def test_keyless_search_sends_no_authorization_header() -> None:
    with patch(
        "haystack_integrations.context._client.request_with_retry",
        return_value=_response({"results": [{"url": "https://example.com", "title": "Example"}]}),
    ) as request:
        result = ContextWebSearch().run(query="Haystack")

    kwargs = request.call_args.kwargs
    assert kwargs["method"] == "POST"
    assert kwargs["url"] == "https://api.context.dev/v1/web/search"
    assert "Authorization" not in kwargs["headers"]
    assert kwargs["json"]["numResults"] == 10
    assert kwargs["json"]["markdownOptions"]["enabled"] is False
    assert result["links"] == ["https://example.com"]


def test_keyless_fetch_uses_the_scrape_endpoint_with_markdown_format() -> None:
    with patch(
        "haystack_integrations.context._client.request_with_retry",
        return_value=_response(SCRAPE_RESPONSE),
    ) as request:
        result = ContextFetcher().run(urls=["https://example.com"])

    kwargs = request.call_args.kwargs
    assert kwargs["method"] == "POST"
    assert kwargs["url"] == "https://api.context.dev/v1/web/scrape"
    assert "Authorization" not in kwargs["headers"]
    assert kwargs["params"] is None
    assert kwargs["json"] == {
        "url": "https://example.com",
        "formats": {"markdown": True},
        "sharedParams": {"mainContentOnly": True},
        "markdownParams": {"includeLinks": True, "includeImages": False},
    }
    document = result["documents"][0]
    assert document.content == "# Example Domain"
    assert document.meta == {
        "title": "Example Domain",
        "url": "https://example.com/",
        "content_length": len(b"# Example Domain"),
    }


@pytest.mark.asyncio
async def test_keyless_fetch_async_sends_no_authorization_header() -> None:
    with patch(
        "haystack_integrations.context._client.async_request_with_retry",
        new=AsyncMock(return_value=_response(SCRAPE_RESPONSE)),
    ) as request:
        result = await ContextFetcher().run_async(urls=["https://example.com"])

    assert "Authorization" not in request.call_args.kwargs["headers"]
    assert request.call_args.kwargs["json"]["formats"] == {"markdown": True}
    assert result["documents"][0].content == "# Example Domain"


def test_keyless_fetch_rejects_parameters_that_need_a_key() -> None:
    with (
        patch("haystack_integrations.context._client.request_with_retry") as request,
        pytest.raises(ContextError, match=r"needs a Context\.dev API key for country, maxAgeMs"),
    ):
        ContextFetcher(scrape_params={"maxAgeMs": 0, "country": "us", "waitForMs": None}).run(
            urls=["https://example.com"]
        )

    request.assert_not_called()


def test_keyless_scrape_body_maps_basic_options() -> None:
    body = keyless_scrape_body(
        "https://example.com",
        {"includeSelectors": ["main"], "excludeSelectors": ["nav"], "includeHTML": False, "url": "ignored"},
    )

    assert body == {
        "url": "https://example.com",
        "formats": {"markdown": True},
        "sharedParams": {"includeSelectors": ["main"], "excludeSelectors": ["nav"]},
    }


def test_keyless_scrape_result_raises_when_markdown_failed() -> None:
    with pytest.raises(ContextError, match="The site did not respond"):
        keyless_scrape_result(
            {
                "url": "https://example.com",
                "markdown": {"requested": True, "success": False, "message": "The site did not respond."},
            }
        )


def test_crawler_without_a_key_fails_clearly() -> None:
    with (
        patch("haystack_integrations.context._client.request_with_retry") as request,
        pytest.raises(ContextError, match=r"ContextCrawler needs a Context\.dev API key") as error,
    ):
        ContextCrawler().run(urls=["https://example.com"])

    assert "https://www.context.dev/signup" in str(error.value)
    request.assert_not_called()


@pytest.mark.asyncio
async def test_crawler_async_without_a_key_fails_clearly() -> None:
    with (
        patch("haystack_integrations.context._client.async_request_with_retry", new=AsyncMock()) as request,
        pytest.raises(ContextError, match="CONTEXT_DEV_API_KEY"),
    ):
        await ContextCrawler().run_async(urls=["https://example.com"])

    request.assert_not_awaited()
