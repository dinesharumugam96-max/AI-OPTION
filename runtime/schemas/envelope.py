"""Provider-neutral message envelope."""

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class MessageType(StrEnum):
    REQUEST = "COM-REQUEST"
    RESPONSE = "COM-RESPONSE"
    EVENT = "COM-EVENT"
    STATUS = "COM-STATUS"
    TASK_DELEGATION = "COM-TASK-DELEGATION"
    HANDOFF = "COM-HANDOFF"
    ACKNOWLEDGEMENT = "COM-ACKNOWLEDGEMENT"
    PARTIAL_RESULT = "COM-PARTIAL-RESULT"
    ERROR = "COM-ERROR"
    ESCALATION = "COM-ESCALATION"
    APPROVAL_REQUEST = "COM-APPROVAL-REQUEST"
    APPROVAL_DECISION = "COM-APPROVAL-DECISION"
    CANCELLATION = "COM-CANCELLATION"
    CONTROL = "COM-CONTROL"


class TrustClass(StrEnum):
    TRUSTED = "trusted"
    UNTRUSTED = "untrusted"
    MIXED = "mixed"


class DataClass(StrEnum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "restricted"


class MessageEnvelope(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    message_id: str = Field(min_length=1)
    message_type: MessageType
    schema_id: str = Field(min_length=1)
    schema_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    sender_id: str = Field(min_length=1)
    sender_version: str = Field(min_length=1)
    recipient_id: str = Field(min_length=1)
    originator_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    correlation_id: str = Field(min_length=1)
    causation_id: str | None = None
    reply_to_message_id: str | None = None
    run_id: str | None = None
    task_id: str | None = None
    authority_context_ref: str | None = None
    trust: TrustClass
    data_classification: DataClass
    content_type: Literal["application/json", "text/plain"] = "application/json"
    payload: dict[str, Any]
    delivery_attempt: int = Field(default=1, ge=1)
    idempotency_key: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    effective_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    expires_at: datetime | None = None

    @model_validator(mode="after")
    def validate_semantics(self) -> "MessageEnvelope":
        governed = {MessageType.REQUEST, MessageType.TASK_DELEGATION, MessageType.HANDOFF, MessageType.APPROVAL_REQUEST, MessageType.CANCELLATION, MessageType.CONTROL}
        if self.message_type in governed and not self.authority_context_ref:
            raise ValueError("governed messages require authority_context_ref")
        replies = {MessageType.RESPONSE, MessageType.ACKNOWLEDGEMENT, MessageType.PARTIAL_RESULT, MessageType.ERROR, MessageType.APPROVAL_DECISION}
        if self.message_type in replies and not self.reply_to_message_id:
            raise ValueError("response-like messages require reply_to_message_id")
        if self.causation_id == self.message_id:
            raise ValueError("a message cannot cause itself")
        if self.expires_at and self.expires_at <= self.created_at:
            raise ValueError("expires_at must follow created_at")
        return self
