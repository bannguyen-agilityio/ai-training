# Chapter 5: Research agents with LangGraph

Ask a question, and a LangGraph graph picks a research assistant, searches the web, summarizes the pages, checks whether the summaries are relevant, then writes a Markdown report.

Source: [roberto-inf/building-llm-applications, `ch05`](https://github.com/roberto-inf/building-llm-applications/tree/main/ch05).

## Setup

Run all commands from the workspace root (`ai-agents-and-applications/`).

```bash
uv sync --all-packages
cp .env.example .env   # skip if you already have .env
```

Set these in `.env`:

| Variable | Purpose |
|----------|---------|
| `OPENAI_API_KEY` | Key for OpenAI or your gateway |
| `OPENAI_BASE_URL` | OpenAI-compatible endpoint. Delete the line to use OpenAI directly |
| `OPENAI_MODEL` | Model name. Defaults to `gpt-5-nano` if unset |

A local endpoint must be running before you start.

## Run it

```bash
uv run --package ch05 python ch05/main.py
uv run --package ch05 python ch05/main.py "How do tides work?"
```

Without an argument, it researches the default question in `main.py`. The report prints after the progress log.

## How it works

```
select_assistant
      |
generate_search_queries <---------------+
      |                                 |
perform_web_searches                    |  under 50% relevant,
      |                                 |  fewer than 3 attempts
summarize_search_results                |
      |                                 |
evaluate_search_relevance --------------+
      |
write_research_report -> END
```

Each node reads the full `ResearchState` and returns a `StateUpdate` holding only the keys it changes.

| File | Contents |
|------|----------|
| `main.py` | Graph definition, routing, entry point |
| `models.py` | Model setup and state types |
| `prompts.py` | Prompt templates |
| `agents/assistant_selector.py` | Picks the assistant |
| `agents/web_researcher.py` | Queries, search, summaries, relevance check |
| `agents/report_writer.py` | Final report |
| `utils/web_searching.py` | DuckDuckGo search with rate limiting, retries, fallback |
| `utils/web_scraping.py` | Page text extraction |
| `utils/llm_json.py` | Validates JSON in model replies |

## Strict typing

```bash
uv run --package ch05 pyright -p ch05
```

Pyright runs in `strict` mode (configured in `pyproject.toml`); expect `0 errors`. VS Code's Pylance uses the same settings when you open the `ch05` folder.

- Data from outside the program (model replies, search results) is validated at runtime with Pydantic. Invalid model replies fall back to defaults.
- Exceptions to strictness: `main.py` relaxes two rules because LangGraph's signatures are partially untyped, and `utils/web_searching.py` ignores one such line for LangChain.

## Tuning

| Constant | File | Default |
|----------|------|---------|
| `NUM_SEARCH_QUERIES` | `agents/web_researcher.py` | 3 |
| `NUM_SEARCH_RESULTS_PER_QUERY` | `agents/web_researcher.py` | 3 |
| `RESULT_TEXT_MAX_CHARACTERS` | `agents/web_researcher.py` | 10000 |
| `MIN_RELEVANCE_PERCENTAGE` | `agents/web_researcher.py` | 50 |
| `MAX_ITERATIONS` | `main.py` | 3 |

The prompts that regenerate queries show three examples. Update them if you change `NUM_SEARCH_QUERIES`.

## Troubleshooting

| Symptom | Cause and fix |
|---------|---------------|
| Hangs or connection errors | The LLM endpoint is unreachable. Check `curl "<OPENAI_BASE_URL>/models"` |
| `Error parsing ...` in the log | The model returned invalid JSON or wrong types. Use a stronger model if it repeats |
| `Using fallback search` | DuckDuckGo failed or rate-limited you. Wait and re-run |
| "Fallback search was used" for real results | The check treats any Wikipedia link in the top two as a fallback (upstream behavior) |
| Scraping fails with `403` or `429` | The site blocks scripts. The page is skipped |
| `primp.BuilderError: Invalid impersonate` | Run `uv sync --all-packages` to restore the pinned `primp` |

## Changes from upstream

**Packaging**
- `requirements.txt` replaced by `pyproject.toml` (uv workspace member).
- `bs4` became `beautifulsoup4`; `duckduckgo-search` and the unused `langchain` were dropped; `primp` is pinned for `ddgs`.
- Omitted `.env_example` (use the root `.env.example`) and `.vscode/launch.json`.

**Typing**
- Added strict Pyright, typed node signatures, and Pydantic validation of model replies.

**Fixes**
- The iteration count is now saved by `evaluate_search_relevance`. Upstream changed it inside the routing function, which LangGraph does not persist, so irrelevant results looped until the recursion limit.
- Search errors are caught with `ddgs` exceptions, matching the library that performs the search.
- Page requests send browser headers and time out after 15 seconds.
- The model and endpoint come from `.env`.
- The question can be passed on the command line.
