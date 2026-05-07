# pylint: disable=import-error
# type: ignore

import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.models import Sequential  # type: ignore
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization  # type: ignore
from tensorflow.keras.optimizers import Adam  # type: ignore
from tensorflow.keras.utils import to_categorical  # type: ignore
import joblib

class FaceTrainer:
    """Train CNN model for face recognition"""
    
    def __init__(self):
        self.img_size = (224, 224)
    
    def load_dataset(self, dataset_path='face_recognition_system/dataset'):
        """Load and prepare dataset"""
        images = []
        labels = []
        
        if not os.path.exists(dataset_path):
            raise Exception(f"Dataset folder not found: {dataset_path}")
        
        print("📂 Loading dataset...")
        for person_name in os.listdir(dataset_path):
            person_path = os.path.join(dataset_path, person_name)
            if not os.path.isdir(person_path):
                continue
            
            count = 0
            for img_file in os.listdir(person_path):
                if img_file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    img = cv2.imread(os.path.join(person_path, img_file))
                    if img is not None:
                        img_resized = cv2.resize(img, self.img_size)
                        images.append(img_resized)
                        labels.append(person_name)
                        count += 1
            print(f"  - {person_name}: {count} images")
        
        if len(images) == 0:
            raise Exception("No images found in dataset")
        
        X = np.array(images) / 255.0
        y = np.array(labels)
        
        label_encoder = LabelEncoder()
        y_encoded = label_encoder.fit_transform(y)
        y_categorical = to_categorical(y_encoded)
        
        print(f"✅ Total images: {len(X)}, Classes: {len(np.unique(y))}")
        return X, y_categorical, label_encoder
    
    def create_model(self, num_classes):
        """Create CNN model"""
        model = Sequential([
            Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 3)),
            BatchNormalization(),
            MaxPooling2D(2, 2),
            
            Conv2D(64, (3, 3), activation='relu'),
            BatchNormalization(),
            MaxPooling2D(2, 2),
            
            Conv2D(128, (3, 3), activation='relu'),
            BatchNormalization(),
            MaxPooling2D(2, 2),
            
            Flatten(),
            Dense(512, activation='relu'),
            Dropout(0.5),
            Dense(num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        return model
    
    def train_model(self, epochs=30):
        """Train the model"""
        try:
            # Load data
            X, y, label_encoder = self.load_dataset()
            
            # Split data
            X_train, X_val, y_train, y_val = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            print(f"📊 Training samples: {len(X_train)}, Validation: {len(X_val)}")
            
            # Create model
            num_classes = y.shape[1]
            model = self.create_model(num_classes)
            model.summary()
            
            # Train
            print("🚀 Training model...")
            history = model.fit(
                X_train, y_train,
                validation_data=(X_val, y_val),
                epochs=epochs,
                batch_size=32,
                verbose=1
            )
            
            # Save model
            os.makedirs('models', exist_ok=True)
            model.save('models/face_model.h5')
            joblib.dump(label_encoder, 'models/label_names.pkl')
            
            val_accuracy = history.history['val_accuracy'][-1]
            print(f"✅ Model saved! Validation accuracy: {val_accuracy:.2%}")
            
            return {
                'success': True,
                'message': f'Model trained! Accuracy: {val_accuracy:.2%}',
                'accuracy': float(val_accuracy)
            }
        
        except Exception as e:
            return {'success': False, 'message': str(e)}