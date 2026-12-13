
from datetime import datetime, timezone
from typing import Any, Optional

from pydantic import BaseModel, Field, ConfigDict

class SecurityEventCreate(BaseModel):
    timestamp: datetime
    source: str = Field(min_length=1)
    event_type: str = Field(min_length=1)

    username: Optional[str] = None
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None

    action: Optional[str] = None
    status: Optional[str] = None
    severity: str = "unknown"

    raw_data: dict[str, Any] = Field(default_factory=dict)

class SecurityEventResponse(SecurityEventCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

class EventBatch(BaseModel):
    events: list[SecurityEventCreate]