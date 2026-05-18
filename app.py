from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

notices = []

class NoticeCreateRequest(BaseModel):
    title: str
    content: str
    is_published: bool = False
    attachedFiles: list = []


@app.post("/api/v1/{user_id}/assignments/{assignmentId}", status_code=201)
def create_notice(request: NoticeCreateRequest):
    new_notice = {
        "id": len(notices) + 1,
        "title": request.title,
        "content": request.content,
        "is_published": request.is_published,
        "attachedFiles": request.attachedFiles,
    }

    if not request.title or not request.attachedFiles:
        raise HTTPException(
            status_code=400,
            detail="과제 첨부 파일과 제목은 필수입니다."
        )

    notices.append(new_notice)
    return {
        "success": True,
        "data": new_notice,
        "message": "과제 제출 성공",
    }
