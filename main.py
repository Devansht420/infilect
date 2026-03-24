import time
import json
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Session

from database import engine, get_db, Base
from models import RequestLog
from service import largest_rectangle

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Largest Rectangle API")


class MatrixRequest(BaseModel):
    matrix: List[List[int]]


class RectangleResponse(BaseModel):
    number: int
    area: int


@app.post("/largest-rectangle", response_model=RectangleResponse)
def get_largest_rectangle(payload: MatrixRequest, db: Session = Depends(get_db)):
    if not payload.matrix or not payload.matrix[0]:
        raise HTTPException(status_code=400, detail="Matrix cannot be empty.")

    start = time.time()
    number, area = largest_rectangle(payload.matrix)
    turnaround_ms = (time.time() - start) * 1000

    log = RequestLog(
        request_payload=json.dumps({"matrix": payload.matrix}),
        response_payload=json.dumps({"number": number, "area": area}),
        turnaround_time_ms=round(turnaround_ms, 4),
    )
    db.add(log)
    db.commit()

    return RectangleResponse(number=number, area=area)


@app.get("/logs")
def get_logs(db: Session = Depends(get_db)):
    logs = db.query(RequestLog).order_by(RequestLog.created_at.desc()).all()
    return [
        {
            "id": log.id,
            "request": json.loads(log.request_payload),
            "response": json.loads(log.response_payload),
            "turnaround_time_ms": log.turnaround_time_ms,
            "created_at": log.created_at,
        }
        for log in logs
    ]