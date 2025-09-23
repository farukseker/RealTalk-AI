from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    user_id: str
    scenario_id: int
    message: str

class ChatResponse(BaseModel):
    reply: str
    score: int
    next_step: str
    completed: bool

class ScenarioListItem(BaseModel):
    id: int
    title: str
    steps: List[str]
    completed: bool
    description: Optional[str]
    poster_url: Optional[str]
    avatar_url: Optional[str]

    model_config = {"from_attributes": True}

__all__: list[str] = ["ChatRequest", "ChatResponse", "ScenarioListItem"]