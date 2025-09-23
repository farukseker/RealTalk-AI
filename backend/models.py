from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, func
from sqlalchemy.orm import relationship
from db import Base

class Scenario(Base):
    __tablename__ = "scenarios"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    steps = relationship("ScenarioStep", back_populates="scenario", cascade="all, delete-orphan")
    description = Column(String, nullable=True)
    poster_url = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)

class ScenarioStep(Base):
    __tablename__ = "scenario_steps"
    id = Column(Integer, primary_key=True, index=True)
    scenario_id = Column(Integer, ForeignKey("scenarios.id"), nullable=False)
    step_number = Column(Integer, nullable=False)
    instruction = Column(String, nullable=False)
    hint = Column(Text, nullable=True)

    scenario = relationship("Scenario", back_populates="steps")

class UserProgress(Base):
    __tablename__ = "user_progress"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, nullable=False)
    scenario_id = Column(Integer, ForeignKey("scenarios.id"))
    current_step = Column(Integer, default=0)
    score = Column(Integer, default=0)

    scenario = relationship("Scenario")

class ChatMessage(Base):
    __tablename__ = "chat_messages"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, nullable=False)
    scenario_id = Column(Integer, ForeignKey("scenarios.id"), nullable=False)
    role = Column(String, nullable=False)
    message = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    scenario = relationship("Scenario")
