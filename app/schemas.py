from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# ==========================
# USER
# ==========================

class UserCreate(BaseModel):
    fullname: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    fullname: str
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


# ==========================
# LOGIN
# ==========================

class Login(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


# ==========================
# TASK
# ==========================

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool

    class Config:
        from_attributes = True


# ==========================
# NOTES
# ==========================

class NoteCreate(BaseModel):
    title: str
    content: str


class NoteResponse(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True


# ==========================
# STUDY PLANNER
# ==========================

class PlannerCreate(BaseModel):
    subject: str
    schedule: str


class PlannerResponse(BaseModel):
    id: int
    subject: str
    schedule: str

    class Config:
        from_attributes = True


# ==========================
# AI CHAT
# ==========================

class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Pertanyaan yang akan dikirim ke StudyMate AI"
    )


class ChatResponse(BaseModel):
    status: str
    question: str
    answer: str