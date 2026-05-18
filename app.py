from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

assignments = []

class AssignmentsCreateRequest(BaseModel):
    title: str
    content: str
    is_published: bool = False
    attachedFiles: list = []
    assignmentId: int = None


@app.patch("/api/v1/{user_id}/assignments/{assignmentId}", status_code=201)
def create_assignment(request: AssignmentsCreateRequest):
    new_assignment = {
        "id": len(assignments) + 1,
        "title": request.title,
        "content": request.content,
        "is_published": request.is_published,
        "attachedFiles": request.attachedFiles,
        "assignmentId": request.assignmentId
    }

    if not request.title or not request.attachedFiles:
        raise HTTPException(
            status_code=400,
            detail="과제 첨부 파일과 제목은 필수입니다."
        )

    assignments.append(new_assignment)
    return {
        "success": True,
        "data": new_assignment,
        "message": "과제 제출 성공",
    }
