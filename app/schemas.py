from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Kind = Literal["lost", "found"]
Status = Literal["open", "resolved"]


class ItemCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str = ""
    kind: Kind
    location: str = Field(default="", max_length=120)
    contact: str = Field(min_length=1, max_length=120)


class ItemUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = None
    kind: Kind | None = None
    location: str | None = Field(default=None, max_length=120)
    contact: str | None = Field(default=None, min_length=1, max_length=120)
    status: Status | None = None


class ItemRead(ItemCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: Status
    created_at: datetime
