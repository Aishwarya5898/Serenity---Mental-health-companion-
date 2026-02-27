#  Serenity – AI Mental Health First Aid Companion

Serenity is a safety-first AI-powered mental health support chatbot designed to provide emotional first-aid assistance for stress, anxiety, loneliness, and crisis situations.

⚠️ This project is built for educational and hackathon purposes and is NOT a replacement for professional medical care.

---

##  Features

###  1. Mental Health Support
- Stress relief techniques
- Anxiety grounding exercises (5-4-3-2-1 method)
- Sleep hygiene suggestions
- Emotional validation for loneliness & sadness

###  2. Crisis Detection & Escalation
The system detects high-risk language such as:
- "I want to die"
- "Kill myself"
- "No reason to live"

When detected, the bot:
- Displays emergency numbers (Ambulance 108, Police 100)
- Shows National Mental Health Helpline (KIRAN – 1800-599-0019)
- Displays two user-provided emergency contacts
- Strongly encourages immediate human support

This ensures a responsible crisis escalation workflow.

---

##  Ethical AI Guidelines

### 1. Not a Medical Professional
Serenity does not diagnose, treat, or replace mental health professionals.

### 2. Safety-First Design
- No harmful advice
- No medical claims
- No triggering content
- Encourages professional help when needed

### 3. Crisis Protocol
High-risk inputs trigger:
- Immediate emergency escalation
- Clear action steps
- National helpline numbers
- Personal emergency contacts

### 4. Privacy
- No permanent data storage
- Session-based chat only
- No external API usage
- No personal data tracking

### 5. Responsible AI Principles
- Human-centered design
- Transparent limitations
- Emotional support, not clinical treatment
- Crisis escalation prioritizes real-world help

---

##  Architecture Overview

- Frontend: Streamlit
- Logic: Rule-based NLP keyword detection
- State Management: Streamlit session state
- Deployment: Streamlit Community Cloud

---

##  How to Run Locally

### Step 1: Install Streamlit
```
pip install streamlit
```

### Step 2: Run App
```
streamlit run app.py
```

Open browser at:
```
http://localhost:8501
```

---

##  Deployment

This app can be deployed for free using:

Streamlit Community Cloud  
https://share.streamlit.io

---

##  Hackathon Deliverables Covered

✔ Mental Health Support Bot  
✔ Safe Conversation Demo  
✔ Crisis Escalation Workflow  
✔ Ethical AI Documentation  
✔ Emergency Contact Integration  
✔ National Helpline Integration  

---

##  Disclaimer

Serenity is not a substitute for licensed medical professionals.  
If you are in immediate danger, contact local emergency services immediately.

---

##  Future Improvements

- AI-powered LLM integration
- Mood tracking dashboard
- Downloadable wellness reports
- Dark/Light theme toggle
- Multi-language support