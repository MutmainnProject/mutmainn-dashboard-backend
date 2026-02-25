import cv2
import numpy as np
import threading
import time
import customtkinter as ctk
from PIL import Image, ImageTk
from ultralytics import YOLO
from deepface import DeepFace

# ألوان مطمئن الرسمية
BLUE = "#1B4F72"
GREEN = "#27AE60"
RED = "#E74C3C"

class MutmainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Mutma'inn Driver Node")
        self.geometry("1200x850")
        self.configure(fg_color="#FFFFFF")
        ctk.set_appearance_mode("light")

        # تحميل الموديلات
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.yolo_model = YOLO('yolov8n.pt')
        
        self.monitoring = False
        self.cap = None
        self.green_buffer = []
        self.bpm_history = [] # لتخزين آخر القراءات وتنعيمها
        self.last_bpm = "--"
        self.emotion = "STABLE"
        self.frame_count = 0
        self.fps = 30.0 

        self.setup_ui()

    def setup_ui(self):
        # Header
        self.header = ctk.CTkFrame(self, fg_color=BLUE, height=70, corner_radius=0)
        self.header.pack(fill="x")
        ctk.CTkLabel(self.header, text="MUTMA'INN | مُطْمَئِنّ", font=("Arial", 28, "bold"), text_color="white").pack(pady=15)

        # Main Layout
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.pack(expand=True, fill="both", padx=20, pady=20)

        # Video/Camera Area
        self.video_label = ctk.CTkLabel(self.content, text="", fg_color="#F0F2F5", corner_radius=20, width=750, height=480)
        self.video_label.grid(row=0, column=0, padx=10)

        # Stats Panel
        self.panel = ctk.CTkFrame(self.content, fg_color="#F9F9F9", corner_radius=20, width=300)
        self.panel.grid(row=0, column=1, sticky="nsew", padx=10)

        ctk.CTkLabel(self.panel, text="DRIVER PULSE", font=("Arial", 16, "bold"), text_color=BLUE).pack(pady=(40,0))
        self.bpm_label = ctk.CTkLabel(self.panel, text="--", font=("Arial", 80, "bold"), text_color=GREEN)
        self.bpm_label.pack()

        ctk.CTkLabel(self.panel, text="EMOTION", font=("Arial", 16, "bold"), text_color=BLUE).pack(pady=(40,0))
        self.emo_label = ctk.CTkLabel(self.panel, text="NORMAL", font=("Arial", 32, "bold"))
        self.emo_label.pack(pady=10)

        # Start/End Button
        self.btn_main = ctk.CTkButton(self, text="START TRIP", fg_color=BLUE, height=60, width=400, font=("Arial", 20, "bold"), command=self.toggle)
        self.btn_main.pack(pady=30)

    def apply_flash(self, frame):
        avg = np.mean(frame)
        if avg < 85:
            frame = cv2.convertScaleAbs(frame, alpha=1.5, beta=50)
        return frame

    def toggle(self):
        if not self.monitoring:
            self.monitoring = True
            self.btn_main.configure(text="END TRIP & CHECK BUS", fg_color=RED)
            threading.Thread(target=self.run_camera, daemon=True).start()
        else:
            self.monitoring = False
            self.btn_main.configure(text="START TRIP", fg_color=BLUE)
            self.check_bus()

    def run_camera(self):
        self.cap = cv2.VideoCapture(0)
        self.green_buffer = []
        
        while self.monitoring:
            ret, frame = self.cap.read()
            if not ret: break
            
            self.frame_count += 1
            frame = self.apply_flash(frame)
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            for (x, y, w, h) in faces:
                roi = frame[y:y+h, x:x+w]
                gh, gw, _ = roi.shape
                # تحديد منطقة الجبهة بدقة أكبر
                forehead = roi[int(gh*0.12):int(gh*0.32), int(gw*0.35):int(gw*0.65)]
                
                if forehead.size > 0:
                    self.green_buffer.append(np.mean(forehead[:, :, 1]))
                
                # التحليل كل 120 فريم (تقريباً 4 ثواني)
                if len(self.green_buffer) > 120:
                    signal = np.array(self.green_buffer)
                    signal = signal - np.mean(signal) # إزالة الـ DC Offset
                    
                    # استخدام تحويل فورير السريع (FFT)
                    fft = np.abs(np.fft.rfft(signal))
                    freqs = np.fft.rfftfreq(len(signal), d=1/self.fps)
                    
                    # فلترة الترددات (بين 0.8Hz و 2.5Hz) أي (48-150 نبضة)
                    relevant_indices = np.where((freqs >= 0.8) & (freqs <= 2.5))[0]
                    
                    if len(relevant_indices) > 0:
                        max_idx = relevant_indices[np.argmax(fft[relevant_indices])]
                        raw_bpm = freqs[max_idx] * 60
                        
                        # --- نظام تنعيم القراءة (Smoothing) ---
                        if 55 < raw_bpm < 145:
                            self.bpm_history.append(raw_bpm)
                            if len(self.bpm_history) > 12: # حفظ آخر 12 قراءة للتنقية
                                self.bpm_history.pop(0)
                            
                            # حساب المتوسط الحالي لضمان الاستقرار
                            smoothed_bpm = int(np.mean(self.bpm_history))
                            self.last_bpm = str(smoothed_bpm)

                    # تدوير البفر للاستمرارية
                    self.green_buffer = self.green_buffer[-60:]

                # موديول المشاعر كل 5 ثواني
                if self.frame_count % 150 == 0:
                    try:
                        res = DeepFace.analyze(roi, actions=['emotion'], enforce_detection=False, silent=True)
                        self.emotion = res[0]['dominant_emotion'].upper()
                    except: pass
                
                cv2.rectangle(frame, (x, y), (x+w, y+h), (39, 174, 96), 2)

            self.update_ui(frame)
        self.cap.release()

    def check_bus(self):
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        cap.release()
        if ret:
            results = self.yolo_model(frame)
            count = sum(1 for r in results for b in r.boxes if int(b.cls[0]) == 0)
            from tkinter import messagebox
            if count > 1:
                messagebox.showwarning("ALERT", f"System found {count-1} child inside!")
            else:
                messagebox.showinfo("SAFE", "Bus is clear.")

    def update_ui(self, frame):
        img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).resize((750, 480))
        imgtk = ImageTk.PhotoImage(img)
        self.video_label.configure(image=imgtk)
        self.video_label.imgtk = imgtk
        self.bpm_label.configure(text=self.last_bpm)
        self.emo_label.configure(text=self.emotion)

if __name__ == "__main__":
    app = MutmainApp()
    app.mainloop()