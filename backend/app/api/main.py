from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from schema.catalog import (
    CollectionRead,
    CollectionCreate,
    CollectionDetailed,
    ItemRead
)
from typing import Any
import crud.catalog as crud


app = FastAPI()

@app.get("/collections")
async def get_collections(db: AsyncSession = Depends(get_db)) -> list[CollectionRead]:
    return await crud.get_collections(db)
     
@app.post("/collection")
async def create_collection(collection_data: CollectionCreate, db: AsyncSession = Depends(get_db)) -> dict[str, Any]:
    collection = await crud.create_collection(db, collection_data)
    return {
        "status": "success",
        "collection_id": collection.id
    }
    
@app.get("/collections/{collection_id}")
async def get_collection(collection_id: int, db: AsyncSession = Depends(get_db)) -> CollectionDetailed:
    collection =  await crud.get_collection(db, collection_id)
    if not collection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="collection not found"
        )
    return collection #type:ignore[return-type]

@app.delete("/collections/{collection_id}")
async def delete_collection(collection_id: int, db: AsyncSession = Depends(get_db)) -> None:
    result = crud.delete_collection(db, collection_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="collection not found"
        )

@app.post("/collections/{collection_id}/item")
async def create_item(collection_id: int, item_data: dict[str, Any], db: AsyncSession = Depends(get_db)) -> dict[str, Any]:
    item = await crud.create_item(db, collection_id, item_data)
    return {
        "status": "success",
        "item_id": item.id
    }

@app.get("/collections/{collection_id}/items")
async def get_collection_items(collection_id: int, db: AsyncSession = Depends(get_db)) -> list[ItemRead]:
    return await crud.get_collection_items(db, collection_id) #type:ignore[return-type]

@app.delete("/collections/{item_id}")
async def delete_item(item_id: int, db: AsyncSession = Depends(get_db)) -> None:
    result = await crud.delete_item(db, item_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="item not found"
        )