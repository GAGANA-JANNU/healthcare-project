# Healthcare Lifecycle AI Agent

Complete project with:
- Login/Register system with JWT
- FastAPI backend
- Streamlit frontend
- SQLite database schema for health lifecycle
- 5+ healthcare/wellness API-style integrations with safe fallbacks
- ML-based risk prediction
- Real-time-like monitoring and alerts
- Medical research summarization
- Voice health query upload placeholder
- Image-based health analysis placeholder
- Error handling for API failures

## Run on Windows

### 1) Open project folder
```bash
cd healthcare_lifecycle_agent
```

### 2) Create virtual environment
```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

If Python 3.11 is not installed:
```bash
py -m venv venv
venv\Scripts\activate
```

### 3) Install requirements
```bash
pip install -r requirements.txt
```

### 4) Start backend
```bash
cd backend
python -m uvicorn app.main:app --reload
```

Backend will run at:
http://127.0.0.1:8000

API docs:
http://127.0.0.1:8000/docs

### 5) Start frontend in another terminal
```bash
cd healthcare_lifecycle_agent
venv\Scripts\activate
cd frontend
streamlit run app.py
```

Frontend will run at:
http://localhost:8501

## Demo Login
Register from frontend first, then login.

## Important
This is an educational project, not medical advice.
