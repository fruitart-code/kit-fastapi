from fastapi import FastAPI

from src.routes import health, users

app = FastAPI(title="Project", version="0.1.0")

app.include_router(health.router)
app.include_router(users.router)
