from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.profile import router as profile_router

app = FastAPI(title="DevConnect Authentication API")

app.include_router(auth_router)
app.include_router(profile_router)
