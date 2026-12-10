from pydantic import BaseModel, ConfigDict, Field
from typing import Literal, Any
from datetime import datetime

class ReadBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class CollectionFieldRead(ReadBase):
    id: int
    collection_id: int
    name: str
    type: str

class CollectionBase(ReadBase):
    id: int
    name: str = Field(..., min_length=1, max_length=100)
    created_at: datetime

class CollectionRead(CollectionBase):
    field_count: int
    item_count: int

class CollectionFieldCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    type: Literal["string", "integer", "float", "date", "category"]

class CollectionCreate(BaseModel):
    name: str
    fields: list[CollectionFieldCreate]

class CollectionDetailed(CollectionBase):
    fields: list[CollectionFieldCreate]

class ItemRead(ReadBase):
    id: int
    data: dict[str, Any]


# collections        (id, name, created_at)
# collection_fields  (id, collection_id, field_name, field_type)
# items              (id, collection_id, data JSONB)