"""Fast structural prompt validation for CI and admission."""

from xml.etree import ElementTree


REQUIRED_TAGS = ("tools", "system", "role", "instructions", "guardrails", "history", "context", "user_query")


def validate_rendered_prompt(prompt: str) -> None:
    wrapped = f"<prompt>{prompt}</prompt>"
    try:
        root = ElementTree.fromstring(wrapped)
    except ElementTree.ParseError as error:
        raise ValueError(f"invalid prompt structure: {error}") from error
    present = {node.tag for node in root.iter()}
    missing = set(REQUIRED_TAGS) - present
    if missing:
        raise ValueError(f"prompt missing required tags: {sorted(missing)}")
