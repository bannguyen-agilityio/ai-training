"""RunnableSequence (the | operator) and RunnableParallel (a dict of branches)."""

import time

from langchain_core.runnables import RunnableLambda, RunnableParallel


def slow_upper(text: str) -> str:
    time.sleep(0.3)
    return text.upper()


def slow_count(text: str) -> int:
    time.sleep(0.3)
    return len(text.split())


def main() -> None:
    clean = RunnableLambda(str.strip)
    parallel = RunnableParallel(upper=slow_upper, words=slow_count)
    chain = clean | parallel  # same as clean.pipe(parallel)

    start = time.perf_counter()
    print(chain.invoke("  hello runnable world  "))
    print(f"two 0.3s branches took {time.perf_counter() - start:.2f}s")
    print(type(chain).__name__, "->", [type(step).__name__ for step in chain.steps])

    # Inside a pipe, a plain dict becomes a RunnableParallel.
    report = {"upper": slow_upper, "original": RunnableLambda(str)} | RunnableLambda(
        lambda d: f"{d['original']} => {d['upper']}"
    )
    print(report.invoke("dict shorthand"))


if __name__ == "__main__":
    main()
