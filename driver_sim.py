import firebase_admin
from firebase_admin import credentials, db
import time
import random

# 1. حطي رابط الداتابيس حقك هنا (تلقينه فوق في صفحة الـ Data في الفايربيس)
database_url = "https://mutmainn-system-default-rtdb.firebaseio.com/"

# ملاحظة: ستحتاجين لتحميل ملف الـ Service Account JSON من إعدادات الفايربيس للربط الرسمي
# لكن للتبسيط الآن، تأكدي أن الداتابيس مفتوحة Rules: true
print("Simulating Mutma'inn Driver Monitor...")

while True:
    pulse = random.randint(70, 110) # محاكاة نبض السائق
    status = "Normal" if pulse < 100 else "High Stress! Alert Admin"
    
    print(f"Driver Pulse: {pulse} BPM - Status: {status}")
    # هنا الكود اللي بيرسل للفيربيس فعلياً (بنكمله أول ما نربط الـ JSON)
    time.sleep(2)