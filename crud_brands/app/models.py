from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Status(Base):
    __tablename__ = "status"

    status_id = Column(Integer, primary_key=True, index=True)
    status_name = Column(String(50), nullable=False)
    status_description = Column(Text)
    status_color_code = Column(String(7))

    brands = relationship("Brand", back_populates="status")


class Brand(Base):
    __tablename__ = "brands"

    brand_id = Column(Integer, primary_key=True, index=True)
    brand_name = Column(String(255), nullable=False)
    brand_status_id = Column(Integer, ForeignKey("status.status_id"), nullable=False)
    brand_slug = Column(String(255), unique=True, nullable=False)
    brand_created_at = Column(DateTime(timezone=True), server_default=func.now())
    brand_updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    status = relationship("Status", back_populates="brands")
