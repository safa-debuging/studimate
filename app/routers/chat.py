from fastapi import APIRouter, HTTPException
from ..schemas import ChatRequest
from ..ai import ask_ai


router = APIRouter(
    prefix="/chat",
    tags=["AI Chat"]
)


@router.post("/")
def chat(data: ChatRequest):

    if not data.question:
        raise HTTPException(
            status_code=400,
            detail="Pertanyaan tidak boleh kosong"
        )


    answer = ask_ai(data.question)


    return {
        "status": "success",
        "question": data.question,
        "answer": answer
    }