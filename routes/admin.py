from fastapi import APIRouter, Depends, Header, HTTPException
from services import resources_db, jwt_handler

router = APIRouter()

# Dependency: get token from "Authorization" header
def require_admin(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid auth header")
    token = authorization.split(" ")[1]
    try:
        payload = jwt_handler.verify_token(token)
        if payload.get("role") != "admin":
            raise HTTPException(status_code=403, detail="Admin access required")
        return payload
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))

@router.get("/resources")
def list_resources(user=Depends(require_admin)):
    return resources_db.get_resources()

@router.get("/stats")
def system_stats(user=Depends(require_admin)):
    return {
        "files": resources_db.count_files(),
        "urls": resources_db.count_urls(),
        "users": resources_db.count_users(),
    }

@router.get("/suggest/{keyword}")
def suggest_tags(keyword: str, user=Depends(require_admin)):
    suggestions = []
    if "essay" in keyword.lower():
        suggestions.append("writing")
    if "rubric" in keyword.lower():
        suggestions.append("grading")
    return {"keyword": keyword, "suggestions": suggestions}
