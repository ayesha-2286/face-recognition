import cv2

class CameraHandler:
    """Handle camera operations"""
    
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.cap = None
    
    def start_camera(self, camera_id=0):
        """Start camera"""
        self.cap = cv2.VideoCapture(camera_id)
        return self.cap.isOpened()
    
    def stop_camera(self):
        """Stop camera"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
    
    def get_frame(self):
        """Get frame from camera"""
        if self.cap:
            ret, frame = self.cap.read()
            return frame if ret else None
        return None
    
    def detect_faces(self, frame):
        """Detect faces in frame"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
        return faces, gray