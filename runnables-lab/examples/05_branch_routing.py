"""Choose a path at run time: RunnableBranch, or a function that returns a Runnable."""

from langchain_core.runnables import RunnableBranch, RunnableLambda

math = RunnableLambda(lambda q: f"[math] {q}")
code = RunnableLambda(lambda q: f"[code] {q}")
general = RunnableLambda(lambda q: f"[general] {q}")


def route(question: str) -> RunnableLambda:
    # A returned Runnable is invoked with the same input.
    if "sum" in question:
        return math
    return code if "python" in question else general


def main() -> None:
    branch = RunnableBranch(
        (lambda q: "sum" in q, math),
        (lambda q: "python" in q, code),
        general,  # default, required
    )
    questions = ["sum 1 and 2", "python loops", "hello"]
    print(branch.batch(questions))
    print(RunnableLambda(route).batch(questions))


if __name__ == "__main__":
    main()
