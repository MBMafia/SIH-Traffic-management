from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Router
from app.routes import traffic, reports, gamification
from app.utilities import sumo_client

app = FastAPI(title="Smart Traffic Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(traffic.router, prefix="/traffic")
app.include_router(reports.router, prefix="/reports")
app.include_router(traffic.router, prefix="/traffic")
app.include_router(reports.router, prefix="/reports")
app.include_router(gamification.router, prefix="/gamification")

@app.get("/")
def home():
    return {"message": "huh"}
