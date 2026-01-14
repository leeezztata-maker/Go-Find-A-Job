from sqlalchemy import Column, Integer, String, DateTime, func
from .database import Base

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    position_title = Column(String, nullable=False)
    location = Column(String)
    status = Column(String, default="已投递")
    fit_score = Column(Integer)
    desire_score = Column(Integer)
    apply_date = Column(DateTime(timezone=True), server_default=func.now())
    notes = Column(String)