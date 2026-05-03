from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(30), default="patient")
    created_at = Column(DateTime, default=datetime.utcnow)

    profile = relationship("HealthProfile", back_populates="user", uselist=False)
    vitals = relationship("Vital", back_populates="user")
    medications = relationship("Medication", back_populates="user")
    goals = relationship("HealthGoal", back_populates="user")
    alerts = relationship("Alert", back_populates="user")

class HealthProfile(Base):
    __tablename__ = "health_profiles"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    age = Column(Integer, default=20)
    gender = Column(String(30), default="not specified")
    blood_group = Column(String(10), default="")
    height_cm = Column(Float, default=160)
    weight_kg = Column(Float, default=55)
    allergies = Column(Text, default="")
    chronic_conditions = Column(Text, default="")
    emergency_contact = Column(String(120), default="")
    insurance_provider = Column(String(120), default="")
    updated_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="profile")

class Vital(Base):
    __tablename__ = "vitals"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    heart_rate = Column(Float)
    systolic_bp = Column(Float)
    diastolic_bp = Column(Float)
    oxygen = Column(Float)
    temperature = Column(Float)
    glucose = Column(Float)
    steps = Column(Integer, default=0)
    sleep_hours = Column(Float, default=0)
    recorded_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="vitals")

class Medication(Base):
    __tablename__ = "medications"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String(120), nullable=False)
    dosage = Column(String(80), default="")
    schedule = Column(String(120), default="")
    notes = Column(Text, default="")
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="medications")

class HealthGoal(Base):
    __tablename__ = "health_goals"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String(150), nullable=False)
    target_value = Column(Float, default=0)
    current_value = Column(Float, default=0)
    unit = Column(String(40), default="")
    status = Column(String(40), default="active")
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="goals")

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    severity = Column(String(30), default="info")
    message = Column(Text, nullable=False)
    resolved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="alerts")

class ResearchSummary(Base):
    __tablename__ = "research_summaries"
    id = Column(Integer, primary_key=True)
    query = Column(String(200))
    summary = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
