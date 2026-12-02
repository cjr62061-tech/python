# STATEMENT: Game ka Score Backend
from fastapi import APIRouter
from pydantic import BaseModel
from database import save_score, get_high_score

router = APIRouter()

class ScoreModel(BaseModel):
    user_email: str
    game: str  # snake, ball, car
    score: int
    snake_color: str = "#25D366"

@router.post("/save-score")
async def save_score_api(data: ScoreModel):
    save_score(data.dict())
    return {"message": f"{data.game} ka Score Save: {data.score}"}

@router.get("/high-score/{user_email}/{game}")
async def high_score(user_email: str, game: str):
    return {"high_score": get_high_score(user_email, game)}