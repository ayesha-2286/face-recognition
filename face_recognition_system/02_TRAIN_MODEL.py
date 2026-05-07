"""
Train CNN Model for Face Recognition
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from face_recognition_system.backend.face_trainer import FaceTrainer

print("="*50)
print("🧠 TRAINING CNN MODEL")
print("="*50)

trainer = FaceTrainer()
result = trainer.train_model(epochs=30)

print("\n" + "="*50)
if result['success']:
    print(f"✅ {result['message']}")
    if 'accuracy' in result:
        print(f"📊 Accuracy: {result['accuracy']:.2%}")
else:
    print(f"❌ Error: {result['message']}")
print("="*50)