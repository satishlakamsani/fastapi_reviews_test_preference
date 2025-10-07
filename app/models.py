from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from datetime import datetime
from .database import Base

class CustomerAIPreference(Base):
    __tablename__ = "customer_ai_preference"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, unique=True, index=True, nullable=False)
    preference = Column(String, nullable=False)  # 'save', 'dontsave', 'rtbf'

class CustomerReview(Base):
    __tablename__ = "customer_review"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, index=True, nullable=False)
    review = Column(Text, nullable=True)
    liked = Column(Boolean, nullable=True)  # True=like, False=dislike, None=no feedback
    rating = Column(Integer, nullable=True)  # 1 to 5
    created_at = Column(DateTime, default=datetime.utcnow)
