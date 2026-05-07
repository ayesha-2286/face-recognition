"""
Deploy Face Recognition Web Application
"""

import sys
import os
import webbrowser
import time

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("="*50)
print("🚀 DEPLOYING FACE RECOGNITION SYSTEM")
print("="*50)

# Check if model exists
model_path = 'models/face_model.yml'
if not os.path.exists(model_path):
    print("⚠️ Warning: No trained model found!")
    print("   Please run 02_TRAIN_MODEL.py first")
    print("   Recognition will not work without model")
    
    choice = input("\nContinue anyway? (y/n): ").strip().lower()
    if choice != 'y':
        exit()

# Open browser automatically
def open_browser():
    time.sleep(2)
    webbrowser.open('http://localhost:5000')
    print("\n🌐 Browser opened at http://localhost:5000")

import threading
threading.Thread(target=open_browser, daemon=True).start()

print("\n✅ Starting web server...")
print("📍 URL: http://localhost:5000")
print("🛑 Press Ctrl+C to stop server")
print("-"*40)

# Run the Flask app
try:
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)
except KeyboardInterrupt:
    print("\n\n👋 Server stopped!")
except Exception as e:
    print(f"\n❌ Error: {e}")