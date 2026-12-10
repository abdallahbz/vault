from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from models.catalog import Collection, CollectionField, Item
from schema.catalog import CollectionCreate, CollectionRead
from typing import Any, Final
from fastapi import HTTPException, status
from datetime import datetime

TYPE_MAP: Final[dict[str, type]] = {
    "string" : str,
    "integer": int,
    "float": float,
    "date": datetime,
    # "category": 
}

REVERSE_TYPE_MAP: Final[dict[type, str]] = {v:k for k, v in TYPE_MAP.items()}


async def create_collection(db: AsyncSession, collection_data: CollectionCreate):
    collection = Collection(name=collection_data.name)
    db.add(collection)
    await db.flush()

    for field in collection_data.fields:
        db.add(CollectionField(
            collection_id=collection.id,
            **field.model_dump()
        ))
    await db.commit()
    await db.refresh(collection, attribute_names=['fields', 'created_at'])
    return collection

async def get_collections(db: AsyncSession):
    field_counts = (
        select(CollectionField.collection_id, func.count().label("field_count"))
        .group_by(CollectionField.collection_id)
        .subquery()
    )

    item_counts = (
        select(Item.collection_id, func.count().label("item_count"))
        .group_by(Item.collection_id)
        .subquery()
    )


    stmt = (
        select(
            Collection,
            func.coalesce(field_counts.c.field_count, 0),
            func.coalesce(item_counts.c.item_count, 0)
        )
        .outerjoin(field_counts, Collection.id == field_counts.c.collection_id)
        .outerjoin(item_counts, Collection.id == field_counts.c.collection_id)
    )
    result = await db.execute(stmt)

    return [
        CollectionRead(
            **collection.__dict__,
            field_count=field_count,
            item_count=item_count
        )
        for collection, field_count, item_count in result.all()
    ]

async def delete_collection(db: AsyncSession, collection_id: int):
    collection = await db.get(Collection, collection_id)
    if not collection:
        return False
    await db.delete(collection)
    await db.commit()
    return True

async def get_collection(db: AsyncSession, collection_id: int):
    stmt = (
        select(Collection)
        .options(selectinload(Collection.fields))
        .where(Collection.id == collection_id)
        )

    result = await db.execute(stmt)
    return result.scalar_one_or_none()

async def get_collection_items(db: AsyncSession, collection_id: int):
    stmt = select(Item.id, Item.data).where(Item.collection_id == collection_id)
    result = await db.execute(stmt)
    return result.mappings().all()

async def create_item(db: AsyncSession, collection_id: int, item_data: dict[str, Any]):
    stmt = select(CollectionField.name, CollectionField.type).where(CollectionField.collection_id == collection_id)
    result = await db.execute(stmt)
    fields = result.all()
    if len(fields) != len(item_data):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=f"fields are mismatching ({len(fields)} fields in given data, {len(item_data)} in schema) {fields=}"
        )

    for name, field_type in fields:
        value = item_data.get(name)
        if not value:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=f"field '{name}' missing"
            )

        if not isinstance(item_data[name], TYPE_MAP[field_type]):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=f"type mismatching: field '{name}' should be of type '{field_type}', got '{REVERSE_TYPE_MAP[type(item_data[name])]}' instead"
            )
    
    item = Item(collection_id=collection_id, data=item_data)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item

async def delete_item(db: AsyncSession, item_id: int):
    item = db.get(Item, item_id)
    if not item:
        return False
    await db.delete(item)
    await db.commit()