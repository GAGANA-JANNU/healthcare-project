from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import auth_routes, health_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Healthcare Lifecycle AI Agent",
    description="Educational healthcare and wellness agent with login, ML, alerts, APIs, voice and image placeholders.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Healthcare Lifecycle AI Agent backend running",
        "docs": "/docs"
    }

app.include_router(auth_routes.router)
app.include_router(health_routes.router)
