# [![Context.dev Haystack Components](https://raw.githubusercontent.com/context-dot-dev/context-haystack/main/docs/assets/context-dev-haystack.png)](https://www.context.dev/)

<p align="center">
  <a href="https://pypi.org/project/context-dev-haystack/"><img alt="PyPI" src="https://shieldcn.dev/pypi/v/context-dev-haystack.svg?size=xs&amp;variant=secondary"></a>
  <a href="https://pypi.org/project/context-dev-haystack/"><img alt="Python" src="https://shieldcn.dev/pypi/python/context-dev-haystack.svg?size=xs&amp;variant=secondary"></a>
  <a href="https://github.com/context-dot-dev/context-haystack/actions/workflows/test.yml"><img alt="Test" src="https://shieldcn.dev/github/ci/context-dot-dev/context-haystack.svg?workflow=test.yml&amp;branch=main&amp;label=Test&amp;size=xs&amp;variant=secondary"></a>
  <a href="LICENSE"><img alt="License" src="https://shieldcn.dev/github/license/context-dot-dev/context-haystack.svg?size=xs&amp;variant=secondary"></a>
</p>

<p align="center">
  <a href="https://link.context.dev/linkedingh"><picture><source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=ri:FaLinkedin"><img alt="Follow us on LinkedIn" src="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;logoColor=fff&amp;logo=ri:FaLinkedin"></picture></a>
  <a href="https://link.context.dev/xgh"><picture><source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=x"><img alt="Follow us on X" src="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;logoColor=fff&amp;logo=x"></picture></a>
  <a href="https://link.context.dev/contextgh"><picture><source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Visit_Context.dev-2563EB.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D"><img alt="Visit Context.dev" src="https://shieldcn.dev/badge/Visit_Context.dev-2563EB.svg?size=xs&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D"></picture></a>
</p>

Haystack components for live web search, webpage and YouTube transcript retrieval, and bounded website crawling with [Context.dev](https://context.dev).

## Installation

```bash
pip install context-dev-haystack
```

## Try without an API key

`ContextWebSearch` and `ContextFetcher` work without an API key, so you can run them with no account, signup, or key:

```python
from haystack_integrations.components.fetchers.context import ContextFetcher
from haystack_integrations.components.websearch.context import ContextWebSearch

links = ContextWebSearch().run(query="latest Next.js release")["links"]
documents = ContextFetcher().run(urls=["https://example.com"])["documents"]
```

With no key configured, both components send requests without an `Authorization` header. Keyless requests cover the basic options: search returns result titles, URLs, and descriptions, and the fetcher returns a page's Markdown. Options such as `include_markdown=True`, `top_k` above the default, screenshots, browser actions, custom headers, and country targeting need a key. Keyless requests are rate limited and never billed, and the limits can change. If one is refused, the error says why.

`ContextCrawler` needs an API key and raises a `ContextError` without one. For production pipelines, anything beyond basic search and scrape, or higher volume, [create a free account](https://www.context.dev/signup) and use an API key. Agents can get one through the [agent signup flow](https://www.context.dev/auth.md).

## API key

Create an API key in the [Context.dev dashboard](https://context.dev/dashboard/api-keys), then export it:

```bash
export CONTEXT_DEV_API_KEY="your-api-key"
```

Components read `CONTEXT_DEV_API_KEY` first and fall back to `CONTEXT_API_KEY`. You can also pass `api_key=Secret.from_token(...)` or any other Haystack `Secret`.

## Components

| Component | Purpose | Import |
| --- | --- | --- |
| `ContextWebSearch` | Search the live web and return ranked Haystack Documents and source links | `haystack_integrations.components.websearch.context` |
| `ContextFetcher` | Fetch webpages or YouTube videos as clean Markdown Documents | `haystack_integrations.components.fetchers.context` |
| `ContextCrawler` | Crawl websites into Documents with explicit page and depth limits | `haystack_integrations.components.fetchers.context` |

All components support both `run()` and `run_async()`, Haystack serialization, custom timeouts, and retry configuration.

## Search the live web

```python
from haystack_integrations.components.websearch.context import ContextWebSearch

search = ContextWebSearch(top_k=5, include_markdown=True)
result = search.run(query="Recent advances in retrieval-augmented generation")

documents = result["documents"]
links = result["links"]
```

Use `include_domains`, `exclude_domains`, `freshness`, and `country` to constrain results. Extra Context.dev Search API fields can be supplied through `search_params`.

## Fetch webpages or YouTube transcripts

```python
from haystack_integrations.components.fetchers.context import ContextFetcher

fetcher = ContextFetcher()
result = fetcher.run(
    urls=[
        "https://haystack.deepset.ai",
        "https://www.youtube.com/watch?v=UF8uR6Z6KLc",
    ]
)

documents = result["documents"]
```

Each URL becomes a Haystack `Document`. Webpages contain clean Markdown and page metadata; supported YouTube URLs return timestamped transcript Markdown.

## Crawl a website

```python
from haystack_integrations.components.fetchers.context import ContextCrawler

crawler = ContextCrawler(crawl_params={"maxPages": 25, "maxDepth": 2})
result = crawler.run(urls=["https://docs.haystack.deepset.ai"])

documents = result["documents"]
```

`ContextCrawler` defaults to one page to prevent accidental credit consumption. Set `maxPages` explicitly for larger crawls.

## Async usage

```python
result = await search.run_async(query="Haystack agents")
documents = result["documents"]
```

The fetcher and crawler process multiple input URLs concurrently in their async methods.

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md) for the Hatch-based development and release workflow.

## License

Apache-2.0. See [LICENSE](LICENSE).
