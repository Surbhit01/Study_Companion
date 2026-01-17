from fastapi import APIRouter
from app.schemas.learning import LearnRequest, LearnResult
from app.services.learner import generate_learning_material

router = APIRouter()

@router.post("/learn", response_model=LearnResult)
def learn_topic(request: LearnRequest):
    return generate_learning_material(request.topic)
