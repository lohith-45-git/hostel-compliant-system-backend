from pydantic import BaseModel
from typing import Optional


class ComplaintCreate(BaseModel):
    title: str
    description: str
    category: str
    owner: str
    priority: Optional[str] = "Medium"