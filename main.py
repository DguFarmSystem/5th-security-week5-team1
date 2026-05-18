from fastapi import FastAPI, HTTPException, status, Response
import uuid
# 1. FastAPI 인스턴스 생성
app = FastAPI()

usernames = ["rlaehddus", "rrrrr"]

@app.get("/assignments/{username}")
def read_item(response: Response, username: str, q: str = None):

    if username in usernames:
        response.status_code = 200  
        return {"assignments": 
        [{
		"id": str(uuid.uuid4()),	
		"assignment_name": "과제명",
		"description": "과제 설명",
		"submission": False,
		"end_time":	"2026-01-01T00:00:00Z"}]
	    }
    
    else:
        response.status_code = 404  
        return {
        "error": {
            "code": "NOT_FOUND",
            "message": "존재하지 않는 유저명 입니다"
	}}
