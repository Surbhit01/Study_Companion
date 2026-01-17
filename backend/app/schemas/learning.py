from pydantic import BaseModel, HttpUrl
from typing import List, Dict

class LearnRequest(BaseModel):
    topic: str

class Section(BaseModel):
    topic: str
    content: str

class Questions(BaseModel):
    topic: str
    

class LearnResult(BaseModel):
    topic: str
    expertise_level: str
    additional_info: str

    # section_title -> explanation
    content: Dict[str, str]

    additional_sources: List[HttpUrl]

    # section_title -> list of questions
    questions: Dict[str, List[str]]