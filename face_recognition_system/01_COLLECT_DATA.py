"""
Face Data Collection Script
Capture face images for training
"""

import cv2
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("="*50)
print("📸 FACE DATA COLLECTION")
print("="*50)

# Get person name
name = input("Enter person's name: ").strip()
if not name:
    print("❌ Name required!")
    exit()

# Create directory
dataset_path = f'face_recognition_system/dataset/{name}'
os.makedirs(dataset_path, exist_ok=True)

# Initialize camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Could not open camera!")
    exit()

print(f"\n✅ Collecting images for: {name}")
print("📋 Instructions:")
print("   - Look straight at the camera")
print("   - Change angles slightly")
print("   - Press SPACE to capture")
print("   - Press Q to quit")
print("-"*40)

count = 0
target_images = 50

while count < target_images:
    ret, frame = cap.read()
    if not ret:
        continue
    
    # Display frame with info
    display = frame.copy()
    cv2.putText(display, f"Name: {name}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.putText(display, f"Images: {count}/{target_images}", (10, 60), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.putText(display, "Press SPACE to capture, Q to quit", (10, 90), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    
    # Detect face and draw rectangle
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)
    
    for (x, y, w, h) in faces:
        cv2.rectangle(display, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    cv2.imshow('Capture Faces', display)
    
    # Handle key presses
    key = cv2.waitKey(1) & 0xFF
    if key == ord(' '):  # Space key
        img_path = os.path.join(dataset_path, f'{name}_{count}.jpg')
        cv2.imwrite(img_path, frame)
        count += 1
        print(f"✅ Captured {count}/{target_images}")
    
    elif key == ord('q'):  # Quit
        break

cap.release()
cv2.destroyAllWindows()

print(f"\n{'='*50}")
print(f"✅ Collection complete!")
print(f"📁 Saved: {dataset_path}")
print(f"📸 Total images: {count}")
print(f"{'='*50}")

if count < 20:
    print("\n⚠️ Warning: Less than 20 images collected!")
    print("   For better accuracy, collect at least 30-50 images.")