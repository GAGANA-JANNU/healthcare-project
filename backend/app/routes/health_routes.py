from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas
from ..auth import get_current_user
from ..services.alerts import generate_alerts_from_vital
from ..services.api_integrations import get_5_healthcare_api_results
from ..services.insights import summarize_research
from ..services.voice_image import analyze_voice_query, analyze_health_image
from ..ml.risk_model import predict_risk

router = APIRouter(prefix="/health", tags=["Health"])

@router.post("/profile", response_model=schemas.ProfileOut)
def create_or_update_profile(data: schemas.ProfileIn, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == user.id).first()
    if not profile:
        profile = models.HealthProfile(user_id=user.id)
        db.add(profile)
    for k, v in data.model_dump().items():
        setattr(profile, k, v)
    db.commit()
    db.refresh(profile)
    return profile

@router.get("/profile")
def get_profile(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.HealthProfile).filter(models.HealthProfile.user_id == user.id).first()

@router.post("/vitals", response_model=schemas.VitalOut)
def add_vitals(data: schemas.VitalIn, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    vital = models.Vital(user_id=user.id, **data.model_dump())
    db.add(vital)
    db.commit()
    db.refresh(vital)

    for severity, message in generate_alerts_from_vital(vital):
        db.add(models.Alert(user_id=user.id, severity=severity, message=message))
    db.commit()
    return vital

@router.get("/vitals")
def list_vitals(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.Vital).filter(models.Vital.user_id == user.id).order_by(models.Vital.recorded_at.desc()).limit(50).all()

@router.get("/risk/latest")
def latest_risk(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    vital = db.query(models.Vital).filter(models.Vital.user_id == user.id).order_by(models.Vital.recorded_at.desc()).first()
    if not vital:
        return {"message": "No vitals found. Add vitals first."}
    return predict_risk(vital)

@router.get("/alerts", response_model=list[schemas.AlertOut])
def alerts(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.Alert).filter(models.Alert.user_id == user.id).order_by(models.Alert.created_at.desc()).limit(30).all()

@router.post("/medications", response_model=schemas.MedicationOut)
def add_medication(data: schemas.MedicationIn, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    med = models.Medication(user_id=user.id, **data.model_dump())
    db.add(med)
    db.commit()
    db.refresh(med)
    return med

@router.get("/medications", response_model=list[schemas.MedicationOut])
def medications(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.Medication).filter(models.Medication.user_id == user.id).all()

@router.post("/goals", response_model=schemas.GoalOut)
def add_goal(data: schemas.GoalIn, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    goal = models.HealthGoal(user_id=user.id, **data.model_dump())
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal

@router.get("/goals", response_model=list[schemas.GoalOut])
def goals(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.HealthGoal).filter(models.HealthGoal.user_id == user.id).all()

@router.get("/apis")
def api_integrations(topic: str = "wellness"):
    return get_5_healthcare_api_results(topic)

@router.get("/research")
def research_summary(query: str = "diabetes wellness", db: Session = Depends(get_db)):
    summary = summarize_research(query)
    row = models.ResearchSummary(query=query, summary=summary)
    db.add(row)
    db.commit()
    return {"query": query, "summary": summary}

@router.post("/voice-query")
async def voice_query(file: UploadFile = File(...)):
    return analyze_voice_query(file.filename)

@router.post("/image-analysis")
async def image_analysis(file: UploadFile = File(...)):
    content = await file.read()
    return analyze_health_image(content)
