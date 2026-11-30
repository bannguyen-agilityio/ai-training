"""Turn your own code into Runnables: RunnableLambda, generators and @chain."""

from collections.abc import Iterator

from langchain_core.runnables import RunnableGenerator, RunnableLambda, chain


def words(_: str) -> Iterator[str]:
    yield from ["streaming ", "one ", "word ", "at ", "a ", "time"]


def shout(chunks: Iterator[str]) -> Iterator[str]:
    for chunk in chunks:
        yield chunk.upper()


@chain
def greet(name: str) -> str:
    # Runnables called inside @chain are traced as its children.
    return RunnableLambda(lambda n: f"Hello, {n}!").invoke(name)


def main() -> None:
    # A generator keeps the stream flowing chunk by chunk.
    streaming = RunnableGenerator(words) | RunnableGenerator(shout)
    print(list(streaming.stream("go")))

    # A plain lambda waits for its whole input, so it emits a single chunk.
    blocking = RunnableGenerator(words) | RunnableLambda(str.upper)
    print(list(blocking.stream("go")))

    print(greet.invoke("Ada"))
    print(RunnableLambda(lambda x: x * 2).map().invoke([1, 2, 3]))


if __name__ == "__main__":
    main()
