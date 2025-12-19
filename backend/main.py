from fastapi import FastAPI
from pydantic import BaseModel
from agent import analyze_error
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class ErrorRequest(BaseModel):
    error: str
    code_context: str

@app.post("/analyze")
def analyze(req: ErrorRequest):
    return {"result": analyze_error(req.error, req.code_context)}


"""{
  "error": "TypeError: Cannot read property 'id' of undefined",
  "code_context": "function getUserId(user) { return user.profile.id; }"
}
"""