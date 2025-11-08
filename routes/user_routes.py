from fastapi import APIRouter, HTTPException
from db.clickhouse import client
from models.user_model import User
from datetime import datetime
from db.redis_client import redis_client

import json


router = APIRouter()



@router.post("/")
async def create_user(user: User):
    user.created_at = datetime.now()

    client.insert(
        table="user",
        data=[(user.id, user.name, user.email, user.created_at)],
        column_names=["id", "name", "email", "created_at"]
    )

    return {"success": "user created successfully"}



@router.get("/{user_id}")
async def get_user(user_id: int):

    cache_key = f"user:{user_id}"

    cache_result = redis_client.get(cache_key)
    if cache_result:
        print("cache hit")
        return json.loads(cache_result)



    result = client.query(
        f"SELECT * FROM user WHERE id = {user_id}"
    ).result_rows

    if not result:
        raise HTTPException(status_code=404, detail="User not found")

    user_row = result[0]
    user_data = {
        "id": user_row[0],
        "name": user_row[1],
        "email": user_row[2],
        "created_at": str(user_row[3])
    }

    redis_client.setex(cache_key, 300, json.dumps(user_data))

    return user_data




@router.put("/{user_id}")
async def update_user(user_id: int, user: User):
    # Delete existing row
    client.command(f"ALTER TABLE user DELETE WHERE id = {user_id}")

    user.created_at = datetime.now()

    # Insert new row
    client.insert(
        table="user",
        data=[(user.id, user.name, user.email, user.created_at)],
        column_names=["id", "name", "email", "created_at"]
    )

    return {"success": "user updated successfully"}



@router.delete("/{user_id}")
async def delete_user(user_id: int):
    client.command(f"ALTER TABLE user DELETE WHERE id = {user_id}")
    return {"success": "user deleted successfully"}
