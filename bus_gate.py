import time
# لنفترض إن هذا السطر يمثل مكتبة التعرف على الوجه
def simulate_face_recognition():
    print("Camera active... Waiting for student face.")
    time.sleep(3) # محاكاة وقت التعرف
    student_name = "Sara Ahmed"
    print(f"Face Detected: {student_name}")
    
    # هنا نرسل للـ Firebase
    # update_firebase("students/sara", {"status": "boarded", "time": "07:15 AM"})
    print("Status updated in Firebase!")

simulate_face_recognition()