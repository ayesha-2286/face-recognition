"""
Run Only Website (No Training Required)
Useful when model is already trained
"""

import sys
import os
import webbrowser
import time

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("="*50)
print("🌐 FACE RECOGNITION WEBSITE")
print("="*50)

# Check model
model_path = 'models/face_model.yml'
if os.path.exists(model_path):
    print("✅ Model found!")
else:
    print("⚠️ No model found! Recognition won't work.")
    print("   Run 02_TRAIN_MODEL.py to train model")

# Open browser
def open_browser():
    time.sleep(2)
    webbrowser.open('http://localhost:5000')

import threading
threading.Thread(target=open_browser, daemon=True).start()

print("\n🚀 Starting web server...")
print("📍 http://localhost:5000")
print("🛑 Press Ctrl+C to stop")
print("-"*40)

# Run app
try:
    from app import app
    app.run(debug=False, host='0.0.0.0', port=5000)
except KeyboardInterrupt:
    print("\n\n👋 Server stopped!")