from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

class Asset(BaseModel):
    name: str
    asset_id: str
    location: str

@app.middleware("http")
async def log_requests(request: Request, call_next):
    print(f"DEBUG: Incoming {request.method} to {request.url}")
    response = await call_next(request)
    return response

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/register/hardware")
async def register_hardware(asset: Asset):
    # This represents your first API (e.g., for physical devices)
    return {"status": "success", "msg": f"Hardware {asset.name} registered to IT Inventory."}

@app.post("/register/software")
async def register_software(asset: Asset):
    # This represents your second API (e.g., for licenses)
    return {"status": "success", "msg": f"Software {asset.name} registered to License Manager."}

