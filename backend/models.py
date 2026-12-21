
from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func

from database import Base


class SavedReport(Base):
    __tablename__ = "saved_reports"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(String(100), unique=True, nullable=False, index=True)
    company_name = Column(String(150), nullable=True)
    email = Column(String(255), nullable=True)
    current_monthly_cost = Column(Float, nullable=False)
    optimized_monthly_cost = Column(Float, nullable=False)
    monthly_savings = Column(Float, nullable=False)
    report_data = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
