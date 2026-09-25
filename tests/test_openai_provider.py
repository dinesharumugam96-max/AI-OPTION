import json
from urllib.parse import urlparse

from ai_option_runtime.llm.provider import (
    ChatMessage,
    LLMProviderConfig,
    OpenAIChatProvider,
)


def test_openai_provider_builds_responses_request():
    captured = {}

    def transport(request, timeout, max_bytes):
        captured["url"] = request.full_url
        captured["headers"] = dict(request.headers)
        captured["timeout"] = timeout
        captured["max_bytes"] = max_bytes
        captured["body"] = json.loads(request.data.decode("utf-8"))
        return json.dumps({"output_text": "COPILOT_OK"}).encode("utf-8")

    config = LLMProviderConfig(
        api_key="test-key",
        model="gpt-5.6-luna",
    )
    provider = OpenAIChatProvider(config, transport=transport)

    result = provider.complete(
        [ChatMessage(role="user", content="Say hello")],
        json_mode=True,
    )

    assert result == "COPILOT_OK"
    assert urlparse(captured["url"]).path == "/v1/responses"
    assert captured["headers"]["Authorization"] == "Bearer test-key"
    assert captured["body"]["model"] == "gpt-5.6-luna"
    assert captured["body"]["input"][0]["content"] == "Say hello"
    assert captured["body"]["text"]["format"]["type"] == "json_object"


def test_openai_provider_requires_api_key():
    provider = OpenAIChatProvider(
        LLMProviderConfig(api_key=""),
        transport=lambda *_: b'{"output_text":"should-not-run"}',
    )

    try:
        provider.complete([ChatMessage(role="user", content="hello")])
    except Exception as exc:
        assert getattr(exc, "code", None) == "OPENAI_API_KEY_MISSING"
    else:
        raise AssertionError("missing API key should fail closed")
