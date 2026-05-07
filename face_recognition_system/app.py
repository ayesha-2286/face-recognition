from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import cv2
import numpy as np
import base64
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from face_recognition_system.backend.face_recognizer import FaceRecognizer
from face_recognition_system.backend.database import Database
from face_recognition_system.backend.face_trainer import FaceTrainer

app = Flask(__name__, 
            static_folder='frontend/static',
            template_folder='frontend/templates')
CORS(app)

face_recognizer = FaceRecognizer()
database = Database()
face_trainer = FaceTrainer()

os.makedirs('face_recognition_system/dataset', exist_ok=True)
os.makedirs('models', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/train')
def train():
    return render_template('train.html')

@app.route('/attendance')
def attendance():
    return render_template('attendance.html')

@app.route('/api/register_face', methods=['POST'])
def register_face():
    try:
        data = request.json
        name = data.get('name')
        images_data = data.get('images', [])
        
        if not name:
            return jsonify({'success': False, 'message': 'Name required'})
        
        person_dir = os.path.join('face_recognition_system/dataset', name)
        os.makedirs(person_dir, exist_ok=True)
        
        for idx, img_data in enumerate(images_data):
            if img_data.startswith('data:image'):
                img_data = img_data.split(',')[1]
            
            img_bytes = base64.b64decode(img_data)
            img_array = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
            
            img_path = os.path.join(person_dir, f'{name}_{idx}.jpg')
            cv2.imwrite(img_path, img)
        
        return jsonify({'success': True, 'message': f'Registered {len(images_data)} images for {name}'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/train_model', methods=['POST'])
def train_model():
    result = face_trainer.train_model()
    return jsonify(result)

@app.route('/api/recognize', methods=['POST'])
def recognize():
    try:
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'success': False, 'message': 'No image provided'})
        
        if image_data.startswith('data:image'):
            image_data = image_data.split(',')[1]
        
        img_bytes = base64.b64decode(image_data)
        img_array = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
        
        result = face_recognizer.recognize_face(img)
        
        if result['success']:
            database.mark_attendance(result['name'])
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/get_attendance', methods=['GET'])
def get_attendance():
    records = database.get_attendance_records()
    return jsonify({'success': True, 'records': records})

@app.route('/api/get_faces', methods=['GET'])
def get_faces():
    faces = []
    dataset_path = 'face_recognition_system/dataset'
    if os.path.exists(dataset_path):
        faces = [d for d in os.listdir(dataset_path) 
                if os.path.isdir(os.path.join(dataset_path, d))]
    return jsonify({'success': True, 'faces': faces})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)