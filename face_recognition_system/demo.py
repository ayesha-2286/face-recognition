"""
Quick Demo of Face Recognition
"""

import cv2
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from face_recognition_system.backend.face_recognizer import FaceRecognizer

print("="*50)
print("🎯 FACE RECOGNITION DEMO")
print("="*50)

recognizer = FaceRecognizer()

if not recognizer.load_model():
    print("❌ No trained model found!")
    print("   Please run 02_TRAIN_MODEL.py first")
    exit()

print("✅ Model loaded!")
print("\n📸 Starting webcam...")
print("   Press 'q' to quit")
print("-"*40)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    result = recognizer.recognize_face(frame)
    
    if result['success']:
        x, y, w, h = result['bbox']
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, result['name'], (x, y-10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    cv2.imshow('Face Recognition Demo', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("\n👋 Demo ended!")