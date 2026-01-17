from app.schemas.learning import LearnResult
from app.agents.crew import StudyCompanion
import re, json
import json_repair

_study_agent = StudyCompanion()

def generate_learning_material(topic: str) -> LearnResult:
    res = _study_agent.crew().kickoff(inputs={'input': topic})
    res_str = extract_json_from_response(str(res))
    print(f"LLM Response: {res_str}")
    try:
        parsed_response = json_repair.loads(res_str)
        return LearnResult(**parsed_response)
    except Exception as e:
        print(f"Error parsing response: {e}")
        raise ValueError(f"Failed to parse JSON from LLM output: {e}")

def extract_json_from_response(text: str) -> str:
    """
    Extracts JSON string from LLM output.
    Handles ```json ... ``` and plain JSON.
    """
    text = text.strip()
    # If starts with code block
    if text.startswith("```"):
        text = re.sub(r"^```json\s*", "", text)
        text = re.sub(r"^```\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        return text.strip()
    # If contains code block
    elif "```json" in text:
        try:
            text = text.split("```json")[1].split("```", 1)[0]
            return text.strip()
        except Exception:
            pass
    # Otherwise, assume plain JSON
    return text


