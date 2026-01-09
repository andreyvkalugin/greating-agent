from fastapi import FastAPI, HTTPException, status, Depends

from service.risk_calculator import AnswerGenerator

app = FastAPI()

@app.post("/verify")
async def verify_user(response: str = Depends(AnswerGenerator())):
    return response