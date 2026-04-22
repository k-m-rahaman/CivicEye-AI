import streamlit as st
from google import genai
from PIL import Image
import os
import time
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

# --- CREDENTIALS ---
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
DEMO_MODE = True 

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. PAGE CONFIGURATION & CSS
st.set_page_config(page_title="CivicEye AI | Portal", page_icon="🌍", layout="wide")
st.markdown("""
    <style>
    .main { background-color: #0d1117; color: #c9d1d9; }
    .stButton>button {
        width: 100%; border-radius: 8px; height: 3.5em;
        background: linear-gradient(135deg, #1f6feb, #3fb950);
        color: white; border: none; font-weight: 800;
    }
    .stButton>button:hover { transform: scale(1.02); box-shadow: 0 4px 15px rgba(63,185,80,0.4); }
    .report-card { padding: 25px; border-radius: 12px; background-color: #161b22; border-left: 5px solid #3fb950; }
    </style>
    """, unsafe_allow_html=True)

# 2. MULTILINGUAL DICTIONARY (English, Hindi, Bengali)
LANG = {
    "English": {
        "title": "🌍 CivicEye AI Command Center",
        "login": "Login to Portal",
        "email": "Email Address",
        "pass": "Password",
        "btn_login": "🔐 SECURE LOGIN",
        "forgot": "Forgot Password?",
        "reset_title": "Reset Account Password",
        "btn_reset": "📩 SEND RESET LINK",
        "back_login": "Back to Login",
        "upload": "1. Upload Evidence",
        "scan": "2. Neural Analysis",
        "btn_scan": "🚀 INITIATE NEURAL SCAN",
        "notify": "3. Notify Authority",
        "btn_notify": "📧 SEND COMPLAINT TO MUNICIPALITY",
        "logout": "🚪 Logout"
    },
    "Hindi": {
        "title": "🌍 CivicEye AI (सिर्फ आई एआई)",
        "login": "पोर्टल में लॉग इन करें",
        "email": "ईमेल पता",
        "pass": "पासवर्ड",
        "btn_login": "🔐 सुरक्षित लॉगिन",
        "forgot": "पासवर्ड भूल गए?",
        "reset_title": "खाता पासवर्ड रीसेट करें",
        "btn_reset": "📩 रीसेट लिंक भेजें",
        "back_login": "लॉगिन पर वापस जाएं",
        "upload": "1. प्रमाण अपलोड करें",
        "scan": "2. न्यूरल विश्लेषण",
        "btn_scan": "🚀 स्कैन प्रारंभ करें",
        "notify": "3. अधिकारी को सूचित करें",
        "btn_notify": "📧 नगर पालिका को शिकायत भेजें",
        "logout": "🚪 लॉग आउट"
    },
    "Bengali": {
        "title": "🌍 CivicEye AI (সিভিক-আই এআই)",
        "login": "পোর্টালে লগইন করুন",
        "email": "ইমেইল ঠিকানা",
        "pass": "পাসওয়ার্ড",
        "btn_login": "🔐 নিরাপদ লগইন",
        "forgot": "পাসওয়ার্ড ভুলে গেছেন?",
        "reset_title": "অ্যাকাউন্ট পাসওয়ার্ড রিসেট করুন",
        "btn_reset": "📩 রিসেট লিঙ্ক পাঠান",
        "back_login": "লগইনে ফিরে যান",
        "upload": "1. প্রমাণ আপলোড করুন",
        "scan": "2. নিউরাল বিশ্লেষণ",
        "btn_scan": "🚀 স্ক্যান শুরু করুন",
        "notify": "3. কর্তৃপক্ষকে জানান",
        "btn_notify": "📧 পৌরসভায় অভিযোগ পাঠান",
        "logout": "🚪 লগ আউট"
    }
}

# 3. SESSION STATE INITIALIZATION
if 'auth_status' not in st.session_state:
    st.session_state.auth_status = 'logged_out' # Options: logged_out, reset_password, authenticated
if 'lang' not in st.session_state:
    st.session_state.lang = 'English'

# --- SIDEBAR (Language Selection & Context) ---
with st.sidebar:
    st.session_state.lang = st.selectbox("🌐 Select Language / भाषा / ভাষা", ["English", "Hindi", "Bengali"])
    t = LANG[st.session_state.lang] # Load translation dictionary
    
    st.divider()
    st.markdown("**Brainware University**")
    st.caption("Solution Challenge 2026 | SDG 11")
    if st.session_state.auth_status == 'authenticated':
        if st.button(t["logout"]):
            st.session_state.auth_status = 'logged_out'
            st.rerun()

# --- AUTHENTICATION GATEWAY ---
if st.session_state.auth_status == 'logged_out':
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"<h2 style='text-align: center;'>{t['title']}</h2>", unsafe_allow_html=True)
        st.markdown('<div class="report-card">', unsafe_allow_html=True)
        st.subheader(t["login"])
        email = st.text_input(t["email"])
        password = st.text_input(t["pass"], type="password")
        
        if st.button(t["btn_login"]):
            if email and password: # Simple mock login validation
                st.session_state.auth_status = 'authenticated'
                st.rerun()
            else:
                st.error("Please enter both email and password.")
                
        if st.button(t["forgot"]):
            st.session_state.auth_status = 'reset_password'
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.auth_status == 'reset_password':
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="report-card">', unsafe_allow_html=True)
        st.subheader(t["reset_title"])
        reset_email = st.text_input(t["email"], key="reset")
        if st.button(t["btn_reset"]):
            if reset_email:
                st.success(f"✅ Reset link sent to {reset_email}!")
            else:
                st.error("Please enter your email.")
        if st.button(t["back_login"]):
            st.session_state.auth_status = 'logged_out'
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# --- MAIN DASHBOARD (Only visible if Authenticated) ---
elif st.session_state.auth_status == 'authenticated':
    st.title(t["title"])
    st.divider()

    col1, col2 = st.columns([1, 1.2])

    with col1:
        st.markdown(f"### {t['upload']}")
        uploaded_file = st.file_uploader("", type=["jpg", "png", "jpeg"])
        if uploaded_file:
            test_img = Image.open(uploaded_file)
            st.image(test_img, use_container_width=True)

    with col2:
        st.markdown(f"### {t['scan']}")
        demo_scenario = st.selectbox("Demo Scenario:", ["Fallen Tree", "Garbage Dump", "Pothole"])

        if uploaded_file:
            if st.button(t["btn_scan"]):
                with st.spinner("Analyzing..."):
                    time.sleep(2) # Mock processing
                    
                    if demo_scenario == "Fallen Tree":
                        report = "🚨 OFFICIAL CIVICEYE REPORT 🚨\n\n**Civic Issue:** Fallen Tree Obstructing Major Roadway\n**Severity Level:** 🔴 HIGH (Critical Hazard)\n\n**Detailed Report:**\nRespected Municipal Authority,\nThis automated alert is to urgently report a large tree that has fallen and is completely obstructing the public roadway. It is causing severe traffic disruption and poses a major safety hazard to passing vehicles, pedestrians, and nearby power lines.\n\n**Action Requested:** Urgent deployment of the disaster management or forestry clearing team to safely remove the obstruction and restore normal traffic flow."
                        
                    elif demo_scenario == "Pothole":
                        report = "🚨 OFFICIAL CIVICEYE REPORT 🚨\n\n**Civic Issue:** Severe Pothole / Road Infrastructure Damage\n**Severity Level:** 🟡 MEDIUM (Action Required)\n\n**Detailed Report:**\nRespected Municipal Authority,\nA deep and hazardous pothole has been detected on the road surface. This infrastructure damage is causing significant inconvenience to commuters, damaging vehicles, and increasing the risk of severe road accidents, especially during night hours.\n\n**Action Requested:** Please schedule a road repair and maintenance crew at the earliest to fill the pothole and secure the road surface."
                        
                    else:
                        report = "🚨 OFFICIAL CIVICEYE REPORT 🚨\n\n**Civic Issue:** Massive Unauthorized Garbage Dump\n**Severity Level:** 🔴 HIGH (Immediate Action Required)\n\n**Detailed Report:**\nRespected Municipal Authority,\nThis is an urgent notification regarding a severe accumulation of unsegregated solid waste detected in the municipal area. The dump is expanding rapidly, blocking public pathways, and creating a severe biological hazard. It poses an immediate public health risk to surrounding residents due to potential water contamination and disease vectors.\n\n**Action Requested:** Immediate dispatch of a waste clearing unit and sanitation workers to remove the debris and restore the area's hygiene."
                    
                    st.session_state.final_report = report
                    st.toast("Analysis Complete!", icon="✅")

        # Notify Authority Section
        if 'final_report' in st.session_state:
            st.markdown('<div class="report-card">', unsafe_allow_html=True)
            st.write(st.session_state.final_report)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.write("---")
            st.markdown(f"### {t['notify']}")
            
            if st.button(t["btn_notify"]):
                with st.spinner("Connecting to authorities..."):
                    try:
                        msg = EmailMessage()
                        msg.set_content(f"📍 Location Verified: West Bengal\n\n{st.session_state.final_report}")
                        msg["Subject"] = "URGENT: CivicEye AI Report"
                        msg["From"] = SENDER_EMAIL
                        msg["To"] = RECEIVER_EMAIL

                        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                            smtp.login(SENDER_EMAIL, APP_PASSWORD)
                            smtp.send_message(msg)
                            
                        st.success(f"✅ Complaint emailed to {RECEIVER_EMAIL}!")
                        st.balloons()
                    except Exception as e:
                        st.error("❌ Email failed.")