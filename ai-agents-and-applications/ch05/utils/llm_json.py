"""Validate the JSON that a model embeds in its reply."""

from pydantic import TypeAdapter


def parse_llm_json[T](
    text: str, adapter: TypeAdapter[T], opening: str, closing: str
) -> T:
    """Parse the outermost ``opening``...``closing`` block of ``text``.

    Raises ``pydantic.ValidationError`` (a ``ValueError``) if the block is
    missing, is not valid JSON, or does not match the expected type.
    """
    start = text.find(opening)
    end = text.rfind(closing) + 1
    return adapter.validate_json(text[start:end], strict=True)
