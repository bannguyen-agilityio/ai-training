"""Reliability: with_retry for transient errors, with_fallbacks for a backup path."""

from langchain_core.runnables import RunnableLambda


def make_flaky(failures: int) -> RunnableLambda:
    calls = {"count": 0}

    def call(text: str) -> str:
        calls["count"] += 1
        print(f"  attempt {calls['count']}")
        if calls["count"] <= failures:
            raise ConnectionError("temporary outage")
        return f"ok: {text}"

    return RunnableLambda(call)


def main() -> None:
    retrying = make_flaky(failures=2).with_retry(
        retry_if_exception_type=(ConnectionError,),
        stop_after_attempt=3,
        wait_exponential_jitter=True,
        exponential_jitter_params={"max": 0.5, "jitter": 0.1},
    )
    print(retrying.invoke("retry"))

    primary = make_flaky(failures=99).with_retry(
        stop_after_attempt=2, wait_exponential_jitter=False
    )
    backup = RunnableLambda(lambda text: f"backup: {text}")
    safe = primary.with_fallbacks([backup], exceptions_to_handle=(ConnectionError,))
    print(safe.invoke("fallback"))

    # return_exceptions keeps one bad item from failing the whole batch.
    strict = RunnableLambda(int)
    print(strict.batch(["1", "two", "3"], return_exceptions=True))


if __name__ == "__main__":
    main()
