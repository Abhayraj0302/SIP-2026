from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="SIP Day 4 Quest API")


class QuestCreate(BaseModel):
    hearts: int = Field(ge=1, le=2)


class Quest(BaseModel):
    quest_id: str
    hearts: int
    success: bool = True


quests: dict[str, Quest] = {}


@app.post("/quest", response_model=Quest, status_code=201)
def create_quest(quest_data: QuestCreate) -> Quest:
    quest_id = str(uuid4())
    quest = Quest(quest_id=quest_id, hearts=quest_data.hearts)
    quests[quest_id] = quest
    return quest


@app.get("/quest/{quest_id}", response_model=Quest)
def get_quest(quest_id: str) -> Quest:
    quest = quests.get(quest_id)
    if quest is None:
        raise HTTPException(status_code=404, detail="Quest not found")
    return quest
