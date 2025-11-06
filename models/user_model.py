from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class User(BaseModel):
    id : int
    name : str
    email : str
    created_at : Optional[datetime]=None