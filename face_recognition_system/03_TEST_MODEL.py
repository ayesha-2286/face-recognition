"""
Test Face Recognition Model in Real-time
"""

import cv2
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from face_recognition_system.backend.face_recognizer import FaceRecognizer

print("="*50)
print("🎯 TESTING FACE RECOGNITION MODEL")
print("="*50)

recognizer = FaceRecognizer()

if not recognizer.load_model():
    print("❌ No trained model found!")
    print("Please run 02_TRAIN_MODEL.py first")
    exit()

print("✅ Model loaded successfully!")
print("\n📸 Starting webcam...")
print("Controls:")
print("   - Press 'q' to quit")
print("   - Press 's' to save current frame")
print("-"*40)

cap = cv2.VideoCapture(0)
frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Recognize face
    result = recognizer.recognize_face(frame)
    
    # Draw results
    if result['success']:
        x, y, w, h = result['bbox']
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
        
        label = f"{result['name']} ({result['confidence']:.2%})"
        cv2.putText(frame, label, (x, y-10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        status = "✅ RECOGNIZED"
        color = (0, 255, 0)
    else:
        status = "❌ NO FACE / LOW CONFIDENCE"
        color = (0, 0, 255)
    
    # Display status
    cv2.putText(frame, f"Status: {status}", (10, 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    cv2.putText(frame, "Press 'q' to quit, 's' to save", (10, 60), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    cv2.imshow('Face Recognition Test', frame)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        cv2.imwrite(f'test_capture_{frame_count}.jpg', frame)
        print(f"📸 Saved: test_capture_{frame_count}.jpg")
    
    frame_count += 1

cap.release()
cv2.destroyAllWindows()
print("\n👋 Test completed!")