"""Change behaviour without rewriting the chain: bind, with_config, configurable parts."""

from langchain_core.language_models import FakeListChatModel
from langchain_core.runnables import ConfigurableField, RunnableConfig, RunnableLambda


def repeat(text: str, times: int = 1) -> str:
    return " ".join([text] * times)


def whoami(text: str, config: RunnableConfig) -> str:
    user = config.get("configurable", {}).get("user", "anonymous")
    return f"{user}: {text} (tags={config.get('tags')})"


def main() -> None:
    # bind fixes keyword arguments.
    print(RunnableLambda(repeat).bind(times=3).invoke("hi"))

    tagged = RunnableLambda(whoami).with_config(tags=["demo"], run_name="whoami")
    print(tagged.invoke("hello", config={"configurable": {"user": "ada"}}))

    # Swap the model per call.
    model = FakeListChatModel(responses=["from model A"]).configurable_alternatives(
        ConfigurableField(id="provider"),
        default_key="a",
        b=FakeListChatModel(responses=["from model B"]),
    )
    print(model.invoke("hi").content)
    print(model.with_config(configurable={"provider": "b"}).invoke("hi").content)

    # Expose one attribute as a run-time setting.
    configurable = FakeListChatModel(responses=["default reply"]).configurable_fields(
        responses=ConfigurableField(id="responses")
    )
    print(configurable.invoke("hi", config={"configurable": {"responses": ["new reply"]}}).content)


if __name__ == "__main__":
    main()
