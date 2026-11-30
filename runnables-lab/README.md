# runnables-lab

Hands-on examples of LangChain's
[Runnables](https://reference.langchain.com/python/langchain-core/runnables), for
[Phase 3: Modular Chaining & LCEL](../docs/03-modular-chaining-and-lcel.md).

Everything runs **offline**: plain functions and a fake chat model stand in for a real LLM.
No API key, no `.env`.

## Setup

You need [uv](https://docs.astral.sh/uv/). Run these from `runnables-lab/`:

```bash
uv sync
uv run python examples/01_invoke_batch_stream.py
```

## The idea

A `Runnable` is a unit of work with one shared interface. Join two with `|` and the result is
also a Runnable, so it gets the same methods.

| One input | Many inputs | Chunked output |
|---|---|---|
| `invoke` / `ainvoke` | `batch` / `abatch` | `stream` / `astream` |

## Examples

Read and run them in order.

| File | Covers | Try it |
|---|---|---|
| `01_invoke_batch_stream.py` | sync and async calls, `max_concurrency` | Batch 50 inputs |
| `02_sequence_parallel.py` | `\|`, `RunnableSequence`, `RunnableParallel` | Add a third slow branch. Does the time grow? |
| `03_passthrough_assign_pick.py` | `RunnablePassthrough`, `assign`, `pick` | Assign an `answer` key built from `context` |
| `04_lambda_generator_chain.py` | `RunnableLambda`, `RunnableGenerator`, `@chain`, `map` | Move the lambda before `shout`. What streams? |
| `05_branch_routing.py` | `RunnableBranch`, function routing | Add a `[sql]` route |
| `06_retry_fallbacks.py` | `with_retry`, `with_fallbacks`, `return_exceptions` | Set `failures=3` in the first demo |
| `07_config_binding.py` | `bind`, `with_config`, configurable fields and alternatives | Add a model `c` |
| `08_events_graph_listeners.py` | `astream_events`, `with_listeners`, `get_graph` | Add a parallel step and redraw the graph |

## Which one do I need?

| I want to... | Use |
|---|---|
| run steps in order | `a \| b` |
| run steps side by side on one input | `RunnableParallel` or a dict |
| keep the input and add to it | `RunnablePassthrough.assign` |
| apply a step to each list item | `.map()` |
| pick a path from the input | a function returning a Runnable, or `RunnableBranch` |
| survive a flaky call | `.with_retry()` |
| switch to a backup | `.with_fallbacks()` |
| change settings per call | `config={"configurable": {...}}` |

## Use a real model

Add a provider and replace `FakeListChatModel`:

```bash
uv add langchain-openai
export OPENAI_API_KEY=your-key
```

```python
from langchain_openai import ChatOpenAI

model = ChatOpenAI(model="gpt-4o-mini")
```

`uv add` edits `pyproject.toml` and `uv.lock`; do not commit that if you are only experimenting.
Never commit API keys.

## Tests

```bash
uv run pytest
uv run ruff check
uv run ruff format --check
```

## Not covered

`RunnableWithMessageHistory` (for conversation state, see LangGraph persistence in Phase 6).
