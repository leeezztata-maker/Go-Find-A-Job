from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ApplicationBase(BaseModel):
    company_name: str
    position_title: str
    location: Optional[str] = None
    status: str = "已投递"
    fit_score: int
    desire_score: int
    notes: Optional[str] = None

class ApplicationCreate(ApplicationBase):
    pass

class ApplicationResponse(ApplicationBase):
    id: int
    apply_date: datetime

    class Config:
        from_attributes = True