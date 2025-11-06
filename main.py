from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get("/")
async def firstEndpoint(name : str | None ):
    return f"hello {name}"