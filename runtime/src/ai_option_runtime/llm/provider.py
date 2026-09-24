"""Provider-neutral chat interface with an Ollama local implementation."""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Mapping, Sequence
from typing import Literal, Protocol
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from pydantic import BaseModel, ConfigDict, Field, field_validator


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

    provider: Literal["ollama"] = "ollama"
    model: str = Field(default="qwen3:8b", min_length=1)
    base_url: str = "http://127.0.0.1:11434"
    timeout_seconds: float = Field(default=120.0, gt=0, le=600)
    temperature: float = Field(default=0.1, ge=0, le=2)
    think: bool = False
    max_response_bytes: int = Field(default=1_000_000, ge=1_024, le=10_000_000)

    @field_validator("base_url")
    @classmethod
    def local_ollama_only(cls, value: str) -> str:
        normalized = value.rstrip("/")
        if normalized not in {
            "http://127.0.0.1:11434",
            "http://localhost:11434",
        }:
            raise ValueError("Ollama base URL must target the local machine")
        return normalized

    @classmethod
    def from_environment(
        cls,
        environment: Mapping[str, str] | None = None,
    ) -> "LLMProviderConfig":
        source = environment if environment is not None else os.environ
        return cls(
            provider=source.get("LLM_PROVIDER", "ollama").casefold(),
            model=source.get("LLM_MODEL", "qwen3:8b"),
            base_url=source.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434"),
            timeout_seconds=float(source.get("LLM_TIMEOUT_SECONDS", "120")),
            temperature=float(source.get("LLM_TEMPERATURE", "0.1")),
            think=source.get("LLM_THINK", "false").strip().casefold() in {"1", "true", "yes", "on"},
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
                "the local model response exceeded the configured limit",
            )
        payload = response.read(max_bytes + 1)
    if len(payload) > max_bytes:
        raise LLMProviderError(
            "LLM_RESPONSE_TOO_LARGE",
            "the local model response exceeded the configured limit",
        )
    return payload


class OllamaChatProvider:
    provider_id = "ollama.local"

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
            "options": {"temperature": self.config.temperature},
        }
        # Qwen3 and other thinking-capable Ollama models can place the visible answer
        # in a thinking field when thinking is enabled. The conversational contract
        # consumes message.content, so explicitly disable thinking for both planner
        # and normal synthesis calls; otherwise a valid model invocation can appear
        # as an empty response and be rejected by the deterministic output guard.
        payload["think"] = self.config.think
        if json_mode:
            payload["format"] = "json"
        request = Request(
            f"{self.config.base_url}/api/chat",
            data=json.dumps(payload, separators=(",", ":")).encode("utf-8"),
            headers={"Content-Type": "application/json"},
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
            raise LLMProviderError(
                "OLLAMA_HTTP_ERROR",
                f"local Ollama returned HTTP {exc.code}",
            ) from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise LLMProviderError(
                "OLLAMA_UNAVAILABLE",
                "local Ollama is unavailable; start Ollama and verify the configured model",
            ) from exc
        except (UnicodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
            raise LLMProviderError(
                "OLLAMA_INVALID_RESPONSE",
                "local Ollama returned an invalid response",
            ) from exc
        message = response.get("message")
        if not isinstance(message, dict):
            raise LLMProviderError(
                "OLLAMA_INVALID_RESPONSE",
                "local Ollama response did not contain a valid message object",
            )
        content = message.get("content")
        if not isinstance(content, str) or not content.strip():
            thinking = message.get("thinking")
            if isinstance(thinking, str) and thinking.strip():
                raise LLMProviderError(
                    "OLLAMA_THINKING_ONLY_RESPONSE",
                    "Ollama returned thinking without visible assistant content; "
                    "set LLM_THINK=false and update Ollama if the model ignores the think flag",
                )
            raise LLMProviderError(
                "OLLAMA_EMPTY_RESPONSE",
                "local Ollama returned no assistant content",
            )
        return content.strip()


def build_chat_provider(
    config: LLMProviderConfig | None = None,
) -> ChatProvider:
    resolved = config or LLMProviderConfig.from_environment()
    return OllamaChatProvider(resolved)


__all__ = [
    "ChatMessage",
    "ChatProvider",
    "LLMProviderConfig",
    "LLMProviderError",
    "OllamaChatProvider",
    "build_chat_provider",
]
