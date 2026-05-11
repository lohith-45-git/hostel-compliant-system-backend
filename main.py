from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine

from routers.auth import router as auth_router
from routers.rooms import router as rooms_router
from routers.complaints import router as complaints_router
from routers import ai

app = FastAPI()

# VERY IMPORTANT
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Routers
app.include_router(auth_router)
app.include_router(rooms_router)
app.include_router(complaints_router)
app.include_router(ai.router)
@app.get("/")
def root():
    return {"message": "API Running"}