import firebase_admin
from firebase_admin import credentials, db
import cv2
import face_recognition
import numpy as np
import os

# 1. إعداد Firebase (تأكدي أن ملف الـ JSON في نفس المجلد)
try:
    cred = credentials.Certificate("serviceAccountKey.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://mutmainn-system-default-rtdb.firebaseio.com/'
    })
    ref = db.reference('bus_data')
except:
    print("Error: Make sure serviceAccountKey.json is in the folder!")

# 2. تحميل Dataset الأطفال
print("Loading Student Dataset...")
known_face_encodings = []
known_face_names = []

# تحميل صورة child-1
child_image = face_recognition.load_image_file("students_dataset/child-1.png")
child_encoding = face_recognition.face_encodings(child_image)[0]
known_face_encodings.append(child_encoding)
known_face_names.append("Child-1") # تقدرين تغيرين الاسم لاسم الطفل الحقيقي

# 3. تشغيل الكاميرا
cap = cv2.VideoCapture(0)
print("System Active: Scanning for Faces & Driver Pulse...")

while True:
    ret, frame = cap.read()
    if not ret: break

    # تقليل حجم الصورة لتسريع التعرف
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # التعرف على الوجوه في الإطار الحالي
    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    current_student = "Scanning..."
    
    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        if True in matches:
            first_match_index = matches.index(True)
            current_student = known_face_names[first_match_index]
            
            # تحديث Firebase بالـ Check-in
            ref.update({
                'last_student': f"{current_student} - Boarded ✅",
                'status': 'Running'
            })

    # محاكاة إرسال النبض (rPPG logic goes here)
    driver_pulse = 78 # هذا الرقم بنربطه بكود الـ rPPG لاحقاً
    ref.update({'driver_pulse': driver_pulse})

    # عرض النتيجة على الكاميرا
    cv2.putText(frame, f"Student: {current_student}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow('Mutma-inn Driver Camera', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()