# pylint: disable=import-error
# type: ignore

import numpy as np
import cv2
import os
import joblib
from tensorflow.keras.models import load_model  # type: ignore

class FaceRecognizer:
    # ... baaki code
import numpy as np
import cv2
import os
import joblib
from tensorflow.keras.models import load_model

class FaceRecognizer:
    """CNN-based Face Recognition"""
    
    def __init__(self):
        self.model = None
        self.label_encoder = None
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.load_model()
    
    def load_model(self):
        """Load trained model if exists"""
        model_path = 'models/face_model.h5'
        encoder_path = 'models/label_names.pkl'
        
        if os.path.exists(model_path) and os.path.exists(encoder_path):
            self.model = load_model(model_path)
            self.label_encoder = joblib.load(encoder_path)
            print("✅ Model loaded successfully")
            return True
        print("⚠️ No trained model found. Please train first.")
        return False
    
    def _preprocess_face(self, face_img):
        """Preprocess face for model"""
        face_resized = cv2.resize(face_img, (224, 224))
        face_normalized = face_resized / 255.0
        return np.expand_dims(face_normalized, axis=0)
    
    def recognize_face(self, frame):
        """Recognize face in frame"""
        if self.model is None:
            return {'success': False, 'message': 'Model not trained yet'}
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 5)
        
        if len(faces) == 0:
            return {'success': False, 'message': 'No face detected'}
        
        # Process first detected face
        (x, y, w, h) = faces[0]
        face_roi = frame[y:y+h, x:x+w]
        
        if face_roi.size == 0:
            return {'success': False, 'message': 'Invalid face region'}
        
        # Predict
        face_input = self._preprocess_face(face_roi)
        predictions = self.model.predict(face_input, verbose=0)
        predicted_class = np.argmax(predictions[0])
        confidence = np.max(predictions[0])
        
        name = self.label_encoder.inverse_transform([predicted_class])[0]
        
        if confidence < 0.7:
            return {
                'success': False, 
                'message': f'Low confidence: {confidence:.2f}',
                'confidence': float(confidence),
                'bbox': [x, y, w, h]
            }
        
        return {
            'success': True,
            'name': name,
            'confidence': float(confidence),
            'bbox': [x, y, w, h]
        }