from datetime import datetime

from sqlalchemy import JSON, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), nullable=False, unique=True, index=True)
    email = Column(String(255), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    profile = relationship("UserProfile", back_populates="user", uselist=False)
    conversations = relationship("Conversation", back_populates="user")
    recommendation_logs = relationship("RecommendationLog", back_populates="user")


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True, index=True)
    gender = Column(String(20))
    age = Column(Integer)
    height = Column(Float)
    weight = Column(Float)
    goal = Column(String(100))
    taste_preferences = Column(JSON)
    dislikes = Column(JSON)
    allergies = Column(JSON)
    medical_conditions = Column(JSON)
    budget_level = Column(String(50))
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="profile")


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation")
    recommendation_logs = relationship("RecommendationLog", back_populates="conversation")
    tool_call_logs = relationship("ToolCallLog", back_populates="conversation")
    langsmith_runs = relationship("LangSmithRun", back_populates="conversation")


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False, index=True)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    conversation = relationship("Conversation", back_populates="messages")


class RecommendationLog(Base):
    __tablename__ = "recommendation_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False, index=True)
    intent = Column(String(100))
    constraints_json = Column(JSON)
    result_json = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="recommendation_logs")
    conversation = relationship("Conversation", back_populates="recommendation_logs")


class ToolCallLog(Base):
    __tablename__ = "tool_call_logs"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False, index=True)
    tool_name = Column(String(100), nullable=False)
    tool_input = Column(JSON)
    tool_output = Column(JSON)
    status = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    conversation = relationship("Conversation", back_populates="tool_call_logs")


class LangSmithRun(Base):
    __tablename__ = "langsmith_runs"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False, index=True)
    trace_id = Column(String(255), index=True)
    run_name = Column(String(255))
    tags_json = Column(JSON)
    metadata_json = Column(JSON)
    status = Column(String(50))
    error_node = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    conversation = relationship("Conversation", back_populates="langsmith_runs")


class RecipeEntity(Base):
    __tablename__ = "recipe_entities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    category = Column(String(100))
    ingredients_json = Column(JSON)
    steps_json = Column(JSON)
    nutrition_json = Column(JSON)
    tags_json = Column(JSON)
    source = Column(String(255))


class RiskRuleEntity(Base):
    __tablename__ = "risk_rule_entities"

    id = Column(Integer, primary_key=True, index=True)
    rule_type = Column(String(50), nullable=False, index=True)
    trigger_word = Column(String(100), nullable=False, index=True)
    description = Column(Text)
    severity = Column(String(20))
    suggestion = Column(Text)
