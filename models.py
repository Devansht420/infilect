from sqlalchemy import Column, Integer, Float, Text, DateTime
from datetime import datetime
from database import Base

class RequestLog(Base):
    __tablename__ = "request_logs"

    id = Column(Integer, primary_key=True, index=True)
    request_payload = Column(Text, nullable=False)
    response_payload = Column(Text, nullable=False)
    turnaround_time_ms = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)