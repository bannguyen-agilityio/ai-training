"""Observe a chain: astream_events, listeners and the graph."""

import asyncio

from langchain_core.runnables import RunnableLambda

strip = RunnableLambda(str.strip).with_config(run_name="strip")
upper = RunnableLambda(str.upper).with_config(run_name="upper")
pipeline = strip | upper


async def show_events() -> None:
    async for event in pipeline.astream_events("  hi  ", version="v2"):
        print(f"  {event['event']:<16} {event['name']}")


def main() -> None:
    asyncio.run(show_events())

    timed = pipeline.with_listeners(
        on_end=lambda run: print(f"took {(run.end_time - run.start_time).total_seconds():.4f}s")
    )
    print(timed.invoke("  listeners  "))

    print(pipeline.get_graph().draw_ascii())  # needs grandalf
    print(pipeline.input_schema.model_json_schema())


if __name__ == "__main__":
    main()
