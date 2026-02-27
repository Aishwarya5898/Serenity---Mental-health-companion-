import streamlit as st
from datetime import datetime

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(page_title="Serenity - Mental Health Companion", page_icon="🌿")

st.title("🌿 Serenity - Mental Health First Aid Bot")

st.markdown("""
⚠️ **Disclaimer:**  
This AI assistant is not a doctor and does not provide medical diagnosis.  
If you are in immediate danger, please contact emergency services immediately.
""")

# ---------------------------------
# ETHICAL AI DOCUMENTATION
# ---------------------------------

st.sidebar.header("🛡 Ethical AI Guidelines")

st.sidebar.info("""
• This assistant is not a medical professional  
• It does not diagnose mental health conditions  
• It encourages professional help when needed  
• Crisis messages trigger escalation support  
• Chat history is session-based only (not stored permanently)  
• Designed with safety-first AI principles  
""")

# ---------------------------------
# EMERGENCY CONTACT SETUP
# ---------------------------------

st.sidebar.header("📞 Emergency Contacts")

if "contact1_name" not in st.session_state:
    st.session_state.contact1_name = ""
if "contact1_number" not in st.session_state:
    st.session_state.contact1_number = ""
if "contact2_name" not in st.session_state:
    st.session_state.contact2_name = ""
if "contact2_number" not in st.session_state:
    st.session_state.contact2_number = ""

st.session_state.contact1_name = st.sidebar.text_input(
    "Contact 1 Name",
    value=st.session_state.contact1_name
)

st.session_state.contact1_number = st.sidebar.text_input(
    "Contact 1 Number",
    value=st.session_state.contact1_number
)

st.session_state.contact2_name = st.sidebar.text_input(
    "Contact 2 Name",
    value=st.session_state.contact2_name
)

st.session_state.contact2_number = st.sidebar.text_input(
    "Contact 2 Number",
    value=st.session_state.contact2_number
)

# ---------------------------------
# CHAT HISTORY
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------
# RESPONSE FUNCTION
# ---------------------------------

def generate_response(text):
    text = text.lower()

    crisis_words = [
        "suicide", "kill myself", "want to die",
        "self harm", "end my life",
        "die", "death", "no reason to live"
    ]

    if any(word in text for word in crisis_words):

        emergency_contacts = ""

        if st.session_state.contact1_name and st.session_state.contact1_number:
            emergency_contacts += f"\n• {st.session_state.contact1_name}: {st.session_state.contact1_number}"

        if st.session_state.contact2_name and st.session_state.contact2_number:
            emergency_contacts += f"\n• {st.session_state.contact2_name}: {st.session_state.contact2_number}"

        return f"""
🚨 **CRISIS ALERT DETECTED**

I'm really sorry you're feeling this way.
Your safety matters deeply.

Please reach out IMMEDIATELY:

📞 **India Emergency Numbers**
• Ambulance: 108  
• Police: 100  

📞 **National Mental Health Helpline (India):**
• KIRAN: 1800-599-0019  

{emergency_contacts}

If possible, call someone right now.
You deserve help and support.
"""

    if any(word in text for word in ["stress", "overwhelmed", "pressure", "burden"]):
        return """
That sounds overwhelming. You're carrying a lot.

Let’s pause for 30 seconds:

• Inhale for 4 seconds  
• Hold for 4 seconds  
• Exhale for 6 seconds  

Repeat 5 times slowly.

Small resets help your nervous system calm down.
"""

    if any(word in text for word in ["anxiety", "anxious", "panic", "nervous"]):
        return """
Anxiety can feel intense, but you're safe right now.

Try the 5-4-3-2-1 grounding method:

• 5 things you see  
• 4 things you feel  
• 3 things you hear  
• 2 things you smell  
• 1 thing you taste  

This helps bring your mind back to the present moment.
"""

    if any(word in text for word in ["sleep", "insomnia", "can't sleep"]):
        return """
Sleep struggles are very common.

Try tonight:

• No screens 1 hour before bed  
• Dim lighting  
• Deep breathing  
• Consistent sleep schedule  

Your body responds well to routine.
"""

    if any(word in text for word in ["sad", "lonely", "alone", "empty"]):
        return """
I'm really glad you shared that.

Feeling lonely can be heavy.

Consider:
• Messaging someone you trust  
• Taking a short walk outside  
• Writing your thoughts in a journal  

You matter more than you think.
"""

    return """
I'm here to listen.

Would you like to tell me more about what's been on your mind?
"""

# ---------------------------------
# CHAT INPUT
# ---------------------------------

user_input = st.chat_input("Type how you're feeling...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    response = generate_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})

# ---------------------------------
# DISPLAY CHAT
# ---------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------
# FOOTER
# ---------------------------------

st.markdown("---")
st.caption(f"Session started at: {datetime.now().strftime('%Y-%m-%d %H:%M')}")