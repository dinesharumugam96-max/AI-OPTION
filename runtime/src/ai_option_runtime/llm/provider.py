"""Provider-neutral OpenAI chat interface for the conversational copilot."""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Mapping, Sequence
from typing import Literal, Protocol
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from pydantic import BaseModel, ConfigDict, Field


class LLMProviderError(RuntimeError):
    """A bounded provider failure safe to expose through a status code."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


class ChatMessage(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=40_000)


class LLMProviderConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    provider: Literal["openai"] = "openai"
    model: str = Field(default="gpt-5.6-luna", min_length=1)
    base_url: str = "https://api.openai.com/v1"
    api_key: str = Field(min_length=1)
    timeout_seconds: float = Field(default=120.0, gt=0, le=600)
    temperature: float = Field(default=0.1, ge=0, le=2)
    max_response_bytes: int = Field(default=1_000_000, ge=1_024, le=10_000_000)

    @classmethod
    def from_environment(
        cls,
        environment: Mapping[str, str] | None = None,
    ) -> "LLMProviderConfig":
        source = environment if environment is not None else os.environ
        api_key = source.get("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise LLMProviderError(
                "OPENAI_API_KEY_MISSING",
                "OPENAI_API_KEY is not configured",
            )
        return cls(
            provider="openai",
            model=source.get("OPENAI_MODEL", "gpt-5.6-luna"),
            base_url=source.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/"),
            api_key=api_key,
            timeout_seconds=float(source.get("LLM_TIMEOUT_SECONDS", "120")),
            temperature=float(source.get("LLM_TEMPERATURE", "0.1")),
        )


class ChatProvider(Protocol):
    provider_id: str
    model_id: str

    def complete(
        self,
        messages: Sequence[ChatMessage],
        *,
        json_mode: bool = False,
    ) -> str: ...


Transport = Callable[[Request, float, int], bytes]


def _urlopen_transport(request: Request, timeout: float, max_bytes: int) -> bytes:
    with urlopen(request, timeout=timeout) as response:
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > max_bytes:
            raise LLMProviderError(
                "LLM_RESPONSE_TOO_LARGE",
                "the OpenAI response exceeded the configured limit",
            )
        payload = response.read(max_bytes + 1)
    if len(payload) > max_bytes:
        raise LLMProviderError(
            "LLM_RESPONSE_TOO_LARGE",
            "the OpenAI response exceeded the configured limit",
        )
    return payload


class OpenAIChatProvider:
    provider_id = "openai.api"

    def __init__(
        self,
        config: LLMProviderConfig | None = None,
        *,
        transport: Transport | None = None,
    ) -> None:
        self.config = config or LLMProviderConfig.from_environment()
        self.model_id = self.config.model
        self._transport = transport or _urlopen_transport

    def complete(
        self,
        messages: Sequence[ChatMessage],
        *,
        json_mode: bool = False,
    ) -> str:
        if not messages:
            raise LLMProviderError("LLM_EMPTY_REQUEST", "at least one message is required")

        payload: dict[str, object] = {
            "model": self.config.model,
            "messages": [message.model_dump(mode="json") for message in messages],
            "stream": False,
        }
        if self.config.temperature is not None:
            payload["temperature"] = self.config.temperature
        if json_mode:
            payload["response_format"] = {"type": "json_object"}

        request = Request(
            f"{self.config.base_url}/chat/completions",
            data=json.dumps(payload, separators=(",", ":")).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.config.api_key}",
            },
            method="POST",
        )
        try:
            raw = self._transport(
                request,
                self.config.timeout_seconds,
                self.config.max_response_bytes,
            )
            response = json.loads(raw.decode("utf-8"))
        except LLMProviderError:
            raise
        except HTTPError as exc:
            detail = ""
            try:
                error_payload = json.loads(exc.read().decode("utf-8"))
                error_obj = error_payload.get("error")
                if isinstance(error_obj, dict):
                    detail = str(error_obj.get("message", "")).strip()
            except Exception:
                detail = ""
            suffix = f": {detail}" if detail else ""
            if exc.code in {401, 403}:
                code = "OPENAI_AUTH_ERROR"
            elif exc.code == 429:
                code = "OPENAI_RATE_LIMITED"
            else:
                code = "OPENAI_HTTP_ERROR"
            raise LLMProviderError(
                code,
                f"OpenAI API returned HTTP {exc.code}{suffix}",
            ) from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise LLMProviderError(
                "OPENAI_UNAVAILABLE",
                "OpenAI API is unavailable; verify network access and the configured API key",
            ) from exc
        except (UnicodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
            raise LLMProviderError(
                "OPENAI_INVALID_RESPONSE",
                "OpenAI API returned an invalid response",
            ) from exc

        choices = response.get("choices")
        if not isinstance(choices, list) or not choices:
            raise LLMProviderError(
                "OPENAI_INVALID_RESPONSE",
                "OpenAI API response did not contain a completion choice",
            )
        first_choice = choices[0]
        if not isinstance(first_choice, dict):
            raise LLMProviderError(
                "OPENAI_INVALID_RESPONSE",
                "OpenAI API returned an invalid completion choice",
            )
        message = first_choice.get("message")
        if not isinstance(message, dict):
            raise LLMProviderError(
                "OPENAI_INVALID_RESPONSE",
                "OpenAI API completion did not contain a valid message",
            )
        content = message.get("content")
        if isinstance(content, str) and content.strip():
            return content.strip()

        raise LLMProviderError(
            "OPENAI_EMPTY_RESPONSE",
            "OpenAI API returned no assistant content",
        )


def build_chat_provider(
    config: LLMProviderConfig | None = None,
) -> ChatProvider:
    resolved = config or LLMProviderConfig.from_environment()
    return OpenAIChatProvider(resolved)


__all__ = [
    "ChatMessage",
    "ChatProvider",
    "LLMProviderConfig",
    "LLMProviderError",
    "OpenAIChatProvider",
    "build_chat_provider",
]
