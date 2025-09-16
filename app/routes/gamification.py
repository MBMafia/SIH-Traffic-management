from fastapi import APIRouter
from fastapi import HTTPException

router = APIRouter()

# Dummy leaderboard
leaderboard = [
    {"user": "mule", "points": 120},
    {"user": "perv", "points": 95},
    {"user": "kedia", "points": 70},
]

@router.get("/leaderboard")
def get_leaderboard():
    return {"status": "ok", "leaderboard": leaderboard}

@router.get("/points/{user_id}")
def get_points(user_id: str):
    user = next((u for u in leaderboard if u["user"] == user_id), None)
    if user:
        return {"status": "ok", "points": user["points"]}
    raise HTTPException(status_code=404, detail="User not found")
