from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str = "patient"

class UserOut(BaseModel):
    id: int
    full_name: str
    email: str
    role: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ProfileIn(BaseModel):
    age: int = 20
    gender: str = "not specified"
    blood_group: str = ""
    height_cm: float = 160
    weight_kg: float = 55
    allergies: str = ""
    chronic_conditions: str = ""
    emergency_contact: str = ""
    insurance_provider: str = ""

class ProfileOut(ProfileIn):
    id: int
    class Config:
        from_attributes = True

class VitalIn(BaseModel):
    heart_rate: float
    systolic_bp: float
    diastolic_bp: float
    oxygen: float
    temperature: float
    glucose: float
    steps: int = 0
    sleep_hours: float = 0

class VitalOut(VitalIn):
    id: int
    recorded_at: datetime
    class Config:
        from_attributes = True

class MedicationIn(BaseModel):
    name: str
    dosage: str = ""
    schedule: str = ""
    notes: str = ""

class MedicationOut(MedicationIn):
    id: int
    active: bool
    class Config:
        from_attributes = True

class GoalIn(BaseModel):
    title: str
    target_value: float
    current_value: float = 0
    unit: str = ""

class GoalOut(GoalIn):
    id: int
    status: str
    class Config:
        from_attributes = True

class AlertOut(BaseModel):
    id: int
    severity: str
    message: str
    resolved: bool
    created_at: datetime
    class Config:
        from_attributes = True
