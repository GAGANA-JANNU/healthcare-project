import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="Healthcare Lifecycle AI Agent", layout="wide")

if "token" not in st.session_state:
    st.session_state.token = None

def headers():
    if st.session_state.token:
        return {"Authorization": f"Bearer {st.session_state.token}"}
    return {}

def api_get(path, params=None):
    try:
        r = requests.get(API + path, headers=headers(), params=params, timeout=10)
        if r.status_code >= 400:
            return None, r.text
        return r.json(), None
    except Exception as e:
        return None, str(e)

def api_post(path, data=None, files=None):
    try:
        if files:
            r = requests.post(API + path, headers=headers(), files=files, timeout=20)
        else:
            r = requests.post(API + path, headers=headers(), json=data, timeout=10)

        if r.status_code >= 400:
            return None, r.text
        return r.json(), None
    except Exception as e:
        return None, str(e)

st.title("🏥 Healthcare Lifecycle AI Agent")
st.caption("Educational healthcare monitoring project")

menu = st.sidebar.radio("Menu", [
    "Login/Register",
    "Dashboard",
    "Profile",
    "Vitals + ML",
    "Medications",
    "Goals",
    "APIs + Research",
    "Voice + Image"
])

# ---------------- LOGIN / REGISTER ----------------
if menu == "Login/Register":
    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            try:
                r = requests.post(
                    API + "/auth/login",
                    data={"username": email, "password": password},
                    timeout=10
                )

                if r.status_code == 200:
                    st.session_state.token = r.json()["access_token"]
                    st.success("Login successful")
                else:
                    st.error("Invalid email or password")
            except Exception as e:
                st.error(e)

    with tab2:
        full_name = st.text_input("Full Name")
        reg_email = st.text_input("Register Email")
        reg_pass = st.text_input("Register Password", type="password")
        role = st.selectbox("Role", ["patient", "doctor", "caregiver"])

        if st.button("Create Account"):
            data = {
                "full_name": full_name,
                "email": reg_email,
                "password": reg_pass,
                "role": role
            }

            res, err = api_post("/auth/register", data)

            if not err:
                st.success("Account created. Now login.")
            else:
                st.error(err)

# login protection
if menu != "Login/Register" and not st.session_state.token:
    st.warning("Please login first")
    st.stop()

# ---------------- DASHBOARD ----------------
elif menu == "Dashboard":
    st.subheader("📊 Dashboard")

    vitals, err1 = api_get("/health/vitals")
    alerts, err2 = api_get("/health/alerts")
    risk, err3 = api_get("/health/risk/latest")
    meds, err4 = api_get("/health/medications")
    goals, err5 = api_get("/health/goals")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Vitals Records", len(vitals or []))
    c2.metric("Alerts", len(alerts or []))
    c3.metric("Medications", len(meds or []))
    c4.metric("Goals", len(goals or []))

    if risk and "risk_level" in risk:
        st.info(f"Latest ML Risk Level: {risk['risk_level'].upper()}")

    if vitals:
        st.subheader("Vitals Table")
        df = pd.DataFrame(vitals)
        st.dataframe(df, use_container_width=True)

        if "recorded_at" in df.columns:
            fig = px.line(
                df.sort_values("recorded_at"),
                x="recorded_at",
                y=["heart_rate", "oxygen", "glucose"],
                title="Health Vitals Trend"
            )
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No vitals added yet. Go to Vitals + ML and submit data.")

    if alerts:
        st.subheader("Recent Alerts")
        for a in alerts[:5]:
            st.warning(f"{a['severity'].upper()} - {a['message']}")

# ---------------- PROFILE ----------------
elif menu == "Profile":
    st.subheader("👤 Health Profile")

    age = st.number_input("Age", 1, 120, 20)
    gender = st.selectbox("Gender", ["female", "male", "other", "not specified"])
    blood_group = st.text_input("Blood Group", "O+")
    height_cm = st.number_input("Height cm", 50.0, 250.0, 160.0)
    weight_kg = st.number_input("Weight kg", 10.0, 250.0, 55.0)
    allergies = st.text_area("Allergies", "No allergies")
    chronic_conditions = st.text_area("Chronic Diseases", "No chronic disease")
    emergency_contact = st.text_input("Emergency Contact", "9876543210")
    insurance_provider = st.text_input("Insurance Provider", "Not Applicable")

    if st.button("Save Profile"):
        data = {
            "age": age,
            "gender": gender,
            "blood_group": blood_group,
            "height_cm": height_cm,
            "weight_kg": weight_kg,
            "allergies": allergies,
            "chronic_conditions": chronic_conditions,
            "emergency_contact": emergency_contact,
            "insurance_provider": insurance_provider
        }

        res, err = api_post("/health/profile", data)

        if not err:
            st.success("Profile saved successfully")
        else:
            st.error(err)

# ---------------- VITALS + ML ----------------
elif menu == "Vitals + ML":
    st.subheader("❤️ Vitals + Machine Learning")

    col1, col2, col3 = st.columns(3)

    with col1:
        heart_rate = st.number_input("Heart Rate", 30.0, 220.0, 80.0)
        systolic_bp = st.number_input("Systolic BP", 70.0, 220.0, 120.0)
        diastolic_bp = st.number_input("Diastolic BP", 40.0, 150.0, 80.0)

    with col2:
        oxygen = st.number_input("Oxygen Level (%)", 50.0, 100.0, 98.0)
        temperature = st.number_input("Temperature °C", 30.0, 45.0, 36.8)
        glucose = st.number_input("Glucose mg/dL", 50.0, 400.0, 100.0)

    with col3:
        steps = st.number_input("Steps", 0, 50000, 5000)
        sleep_hours = st.number_input("Sleep Hours", 0.0, 16.0, 7.0)

    if st.button("Submit Vitals"):
        data = {
            "heart_rate": heart_rate,
            "systolic_bp": systolic_bp,
            "diastolic_bp": diastolic_bp,
            "oxygen": oxygen,
            "temperature": temperature,
            "glucose": glucose,
            "steps": steps,
            "sleep_hours": sleep_hours
        }

        res, err = api_post("/health/vitals", data)

        if not err:
            st.success("Vitals saved successfully and alerts generated")
        else:
            st.error(err)

    if st.button("Predict Latest Risk"):
        risk, err = api_get("/health/risk/latest")

        if not err:
            st.json(risk)
        else:
            st.error(err)

# ---------------- MEDICATIONS ----------------
elif menu == "Medications":
    st.subheader("💊 Medication Tracker")

    name = st.text_input("Medicine Name", "Paracetamol")
    dosage = st.text_input("Dosage", "500mg")
    schedule = st.text_input("Schedule", "Morning after food")
    notes = st.text_area("Notes", "Take after meals")

    if st.button("Add Medication"):
        data = {
            "name": name,
            "dosage": dosage,
            "schedule": schedule,
            "notes": notes
        }

        res, err = api_post("/health/medications", data)

        if not err:
            st.success("Medication saved successfully")
        else:
            st.error(err)

    meds, err = api_get("/health/medications")

    if meds:
        st.subheader("Saved Medications")
        st.dataframe(pd.DataFrame(meds), use_container_width=True)

# ---------------- GOALS ----------------
elif menu == "Goals":
    st.subheader("🎯 Health Goals")

    title = st.text_input("Goal Title", "Daily Walking")
    target_value = st.number_input("Target Value", 0.0, 100000.0, 10000.0)
    current_value = st.number_input("Current Value", 0.0, 100000.0, 3000.0)
    unit = st.text_input("Unit", "steps")

    if st.button("Add Goal"):
        data = {
            "title": title,
            "target_value": target_value,
            "current_value": current_value,
            "unit": unit
        }

        res, err = api_post("/health/goals", data)

        if not err:
            st.success("Goal saved successfully")
        else:
            st.error(err)

    goals, err = api_get("/health/goals")

    if goals:
        st.subheader("Saved Goals")
        st.dataframe(pd.DataFrame(goals), use_container_width=True)

# ---------------- API + RESEARCH ----------------
elif menu == "APIs + Research":
    st.subheader("🌐 Healthcare API Integration")

    topic = st.text_input("Health Topic", "wellness")

    if st.button("Fetch API Integrations"):
        data, err = api_get("/health/apis", {"topic": topic})

        if not err:
            st.json(data)
        else:
            st.error(err)

    st.subheader("📚 Medical Research Summary")

    query = st.text_input("Research Query", "diabetes wellness")

    if st.button("Generate Research Summary"):
        data, err = api_get("/health/research", {"query": query})

        if not err:
            st.success(data["summary"])
        else:
            st.error(err)

# ---------------- VOICE + IMAGE ----------------
elif menu == "Voice + Image":
    st.subheader("🎤 Voice Query")

    audio = st.file_uploader("Upload voice file", type=["mp3", "wav", "m4a"])

    if audio and st.button("Analyze Voice"):
        files = {"file": (audio.name, audio.getvalue(), audio.type)}
        res, err = api_post("/health/voice-query", files=files)

        if not err:
            st.json(res)
        else:
            st.error(err)

    st.subheader("🖼️ Image Analysis")

    image = st.file_uploader("Upload health image", type=["jpg", "jpeg", "png"])

    if image and st.button("Analyze Image"):
        files = {"file": (image.name, image.getvalue(), image.type)}
        res, err = api_post("/health/image-analysis", files=files)

        if not err:
            st.json(res)
        else:
            st.error(err)