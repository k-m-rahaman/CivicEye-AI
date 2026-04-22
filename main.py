import os
import cv2
import time
import smtplib
import geocoder
from dotenv import load_dotenv
from ultralytics import YOLO
from email.message import EmailMessage

# ---------------- 1. INITIALIZATION ----------------
load_dotenv()

# Fetching credentials from .env
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
RECEIVER_EMAIL = "recievers7@gmail.com"

# Set this to False if you want it to use real AI detection
DEMO_MODE = True 

# Load Model (This will auto-download if you deleted the .pt file)
model = YOLO("yolov8n.pt")

# ---------------- 2. FUNCTIONS ----------------

def get_location():
    try:
        g = geocoder.ip('me')
        if g.city and g.state:
            return f"{g.city}, {g.state}"
        return "Mallarpur, West Bengal" # Default to your current location
    except Exception:
        return "Barasat, West Bengal"

def generate_letter(issue, location):
    return f"""
To,
The Municipal Authority

Subject: Urgent Complaint regarding {issue}

Respected Sir/Madam,

I am writing to report a civic issue regarding {issue} observed at {location}.
This situation is causing significant inconvenience and poses a public health/safety risk.

Kindly look into this matter and take necessary action at the earliest.

Thanking you.

Sincerely,
A Concerned Citizen (via CivicEye AI)
"""

def send_email(letter):
    try:
        msg = EmailMessage()
        msg.set_content(letter)
        msg["Subject"] = "CIVIC ISSUE REPORT: Automated Detection"
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER_EMAIL, APP_PASSWORD)
            smtp.send_message(msg)
        print(f"✅ SUCCESS: Email sent to {RECEIVER_EMAIL}")
    except Exception as e:
        print(f"❌ EMAIL ERROR: {e}")

def detect_issue(frame):
    if DEMO_MODE:
        return "garbage accumulation"

    # Real AI detection logic
    results = model(frame, conf=0.5, verbose=False)
    for box in results[0].boxes:
        label = model.names[int(box.cls[0])]
        # Mapping standard objects to civic issues
        if label in ["bottle", "cup", "handbag"]:
            return "littering/garbage accumulation"
        elif label in ["bench", "chair"]:
            return "broken public property"
    return None

# ---------------- 3. MAIN LOOP ----------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ CAMERA ERROR: Could not open webcam.")
    exit()

print("🚀 CivicEye AI Active")
print("👉 Press 'C' to Capture & Report | 'ESC' to Exit")

last_sent_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Add UI overlay to the camera feed
    cv2.putText(frame, "CivicEye AI: Press 'C' to Report", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("CivicEye AI Prototype", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        print("\n📸 Capturing and analyzing...")
        issue = detect_issue(frame)

        if issue:
            location = get_location()
            print(f"📍 Location identified: {location}")
            
            letter = generate_letter(issue, location)
            print("📄 Complaint Drafted.")

            # 10-second cooldown to prevent spamming
            if time.time() - last_sent_time > 10:
                send_email(letter)
                last_sent_time = time.time()
            else:
                print("⚠️ COOLDOWN: Please wait a few seconds before reporting again.")
        else:
            print("❌ No civic issues detected in the frame.")

    elif key == 27: # ESC key
        break

cap.release()
cv2.destroyAllWindows()