### 🏛️ CivicEye AI: Automated Infrastructure Reporting Portal

CivicEye AI is an intelligent, web-based platform designed to bridge the gap between citizens and municipal authorities. By utilizing Computer Vision and Generative AI, it automates the process of identifying civic hazards—such as potholes and garbage dumps—and instantly routes formal reports to the correct government departments.

This project was developed for the Google Solution Challenge 2026, focusing on UN Sustainable Development Goal 11: Sustainable Cities and Communities.

### 🚀 Key Features
Multilingual Support: Accessible UI in English, Hindi, and Bengali, ensuring inclusivity for diverse communities across India.

Neural Analysis: Uses YOLOv8 for object detection and Google Gemini 2.0 Flash to analyze evidence and generate formal, actionable complaints.

Automated Action: Built-in SMTP integration that instantly emails the generated report to the nearest municipal authority.

Modern Dashboard: A professional, responsive UI built with Streamlit that works seamlessly on both mobile and desktop.

### 🛠️ Tech Stack
Frontend: Streamlit

AI/ML: Google Gemini API, YOLOv8

Language: Python 3.x

Communication: SMTP (Simple Mail Transfer Protocol)

Environment: MSYS2 / GCC (Local Development)

### 📂 Project Structure

CivicEye_AI/
├── .env                # API Keys & Email Credentials (Hidden)
├── app_web.py          # Main Streamlit Application
├── requirements.txt    # Python Dependencies
├── README.md           # Documentation
└── images/             # UI Screenshots and Demo Visuals

### ⚙️ Installation & Setup
1. Clone the repository:
git clone https://github.com/YOUR_USERNAME/CivicEye_AI.git
cd CivicEye_AI

2. Install dependencies:
pip install -r requirements.txt

3. Configure Environment Variables:
Create a .env file in the root directory:
GEMINI_API_KEY=your_google_ai_key
SENDER_EMAIL=your_email@gmail.com
APP_PASSWORD=your_16_digit_app_password
RECEIVER_EMAIL=authority_email@gmail.com

4. Run the application:
streamlit run app_web.py

### 👨‍💻 The Team Nagorik
Kazi Mustafijur Rahaman – Lead Developer & AI Integration

Rahul, Satak, Ishan, Megha – Collaborators & Project Research