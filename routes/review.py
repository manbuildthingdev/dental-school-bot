from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class EssayReviewRequest(BaseModel):
    text: str

@router.post("/")
def review_essay(request: EssayReviewRequest):
    score = len(request.text.split()) % 100  # dummy scoring
    return {
        "score": score,
        "feedback": "This is placeholder feedback. Upload rubric to customize.",
        "link": "http://example.com/lesson"
    }
