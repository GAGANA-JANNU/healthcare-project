# ER Diagram Entities

Use this in draw.io / diagrams.net.

## USERS
- id PK
- full_name
- email UNIQUE
- hashed_password
- role
- created_at

## HEALTH_PROFILES
- id PK
- user_id FK
- age
- gender
- blood_group
- height_cm
- weight_kg
- allergies
- chronic_conditions
- emergency_contact
- insurance_provider

## VITALS
- id PK
- user_id FK
- heart_rate
- systolic_bp
- diastolic_bp
- oxygen
- temperature
- glucose
- steps
- sleep_hours
- recorded_at

## MEDICATIONS
- id PK
- user_id FK
- name
- dosage
- schedule
- notes
- active

## HEALTH_GOALS
- id PK
- user_id FK
- title
- target_value
- current_value
- unit
- status

## ALERTS
- id PK
- user_id FK
- severity
- message
- resolved
- created_at

## RESEARCH_SUMMARIES
- id PK
- query
- summary
- created_at

Relationships:
- USER 1 to 1 HEALTH_PROFILE
- USER 1 to many VITALS
- USER 1 to many MEDICATIONS
- USER 1 to many HEALTH_GOALS
- USER 1 to many ALERTS
