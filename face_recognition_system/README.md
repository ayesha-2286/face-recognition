# Face Recognition System - Models Folder

## Files Description

| File | Purpose |
|------|---------|
| `01_COLLECT_DATA.py` | Capture face images for training |
| `02_TRAIN_MODEL.py` | Train CNN model on collected images |
| `03_TEST_MODEL.py` | Test model performance in real-time |
| `04_DEPLOY.py` | Deploy full web application |
| `05_WEBSITE_ONLY.py` | Run only website (no training) |
| `demo.py` | Quick demo of recognition |

## Generated Files (Auto Created)

| File | Description |
|------|-------------|
| `face_model.yml` | Trained CNN model |
| `label_names.pkl` | Encoded labels for faces |

## Usage Order

1. Run `01_COLLECT_DATA.py` - Collect 30-50 images per person
2. Run `02_TRAIN_MODEL.py` - Train the CNN model
3. Run `03_TEST_MODEL.py` - Test recognition
4. Run `04_DEPLOY.py` - Start web app

## Commands

```bash
# Collect data
python models/01_COLLECT_DATA.py

# Train model
python models/02_TRAIN_MODEL.py

# Test model
python models/03_TEST_MODEL.py

# Deploy web app
python models/04_DEPLOY.py