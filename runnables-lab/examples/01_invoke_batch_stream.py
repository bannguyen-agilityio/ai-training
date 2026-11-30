"""The Runnable protocol: every component has invoke, batch, stream and async twins."""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("Tell me about {topic}")
# A fake model with a fixed reply, so no API key is needed.
model = FakeListChatModel(responses=["Runnables compose."])
chain = prompt | model | StrOutputParser()


async def run_async() -> None:
    print("ainvoke:", await chain.ainvoke({"topic": "LCEL"}))
    print("abatch: ", await chain.abatch([{"topic": "a"}, {"topic": "b"}]))
    print("astream:", [chunk async for chunk in chain.astream({"topic": "LCEL"})][:5])


def main() -> None:
    print("invoke: ", chain.invoke({"topic": "LCEL"}))
    inputs = [{"topic": f"item {i}"} for i in range(5)]
    print("batch:  ", chain.batch(inputs, config={"max_concurrency": 2}))
    print("stream: ", list(chain.stream({"topic": "LCEL"}))[:5])
    asyncio.run(run_async())


if __name__ == "__main__":
    main()
