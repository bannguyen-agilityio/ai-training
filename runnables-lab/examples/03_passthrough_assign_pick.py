"""Carry data through a chain: RunnablePassthrough, assign and pick."""

from operator import itemgetter

from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnablePassthrough

DOCS = {"lcel": "LCEL composes Runnables.", "uv": "uv manages Python projects."}


def retrieve(question: str) -> str:
    return next((text for key, text in DOCS.items() if key in question.lower()), "No match.")


def main() -> None:
    both = RunnableParallel(question=RunnablePassthrough(), context=retrieve)
    print(both.invoke("What is LCEL?"))

    # assign adds keys and keeps the existing ones; pick selects keys.
    chain = RunnablePassthrough.assign(
        context=itemgetter("question") | RunnableLambda(retrieve)
    ).assign(length=lambda d: len(d["context"]))
    state = {"question": "What is uv?", "user": "dev"}
    print(chain.invoke(state))
    print(chain.pick(["question", "context"]).invoke(state))


if __name__ == "__main__":
    main()
