from fastapi import FastAPI
from app.routes.learn import router as learn_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Study Companion API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(learn_router)
