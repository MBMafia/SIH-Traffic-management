from fastapi import APIRouter
from app.utilities import sumo_client

router = APIRouter()

@router.get("/status")
def get_status():
    return {"status": "ok", "data": sumo_client.get_vehicle_data()}

@router.get("/signals")
def get_signals():
    return {"status": "ok", "signals": sumo_client.get_signal_data()}

@router.get("/density")
def get_density():
    vehicles = sumo_client.get_vehicle_data()
    density = [{"junction": j["junction"], "density": j["vehicles"] / 50.0} for j in vehicles]
    return {"status": "ok", "density": density}

@router.get("/corridor")
def get_corridor():
    return {"status": "ok", "corridor": sumo_client.get_emergency_corridor_status()}

@router.get("/environment")
def get_environment():
    return {"status": "ok", "environment": sumo_client.get_environment_metrics()}
