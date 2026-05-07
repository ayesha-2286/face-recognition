import csv
import os
from datetime import datetime

class Database:
    """Handle attendance using CSV file"""
    
    def __init__(self, csv_path='face_recognition_system/data/attendance.csv'):
        self.csv_path = csv_path
        os.makedirs(os.path.dirname(self.csv_path), exist_ok=True)
        self._init_database()
    
    def _init_database(self):
        """Initialize CSV with headers if not exists"""
        if not os.path.exists(self.csv_path):
            with open(self.csv_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Name', 'Date', 'Time', 'Timestamp'])
            print("✅ Attendance database created")
    
    def mark_attendance(self, name):
        """Mark attendance for a person"""
        now = datetime.now()
        today = now.date()
        current_time = now.strftime("%H:%M:%S")
        timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
        
        # Check if already marked today
        if self._is_marked_today(name, today):
            return False
        
        # Add attendance
        with open(self.csv_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([name, today, current_time, timestamp])
        
        print(f"✅ Attendance marked for {name} at {timestamp}")
        return True
    
    def _is_marked_today(self, name, today):
        """Check if already marked today"""
        if not os.path.exists(self.csv_path):
            return False
        
        with open(self.csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row['Name'] == name and row['Date'] == str(today):
                    return True
        return False
    
    def get_attendance_records(self):
        """Get all attendance records"""
        records = []
        if os.path.exists(self.csv_path):
            with open(self.csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                records = list(reader)
        return records[::-1]  # Latest first
    
    def get_today_attendance(self):
        """Get today's attendance"""
        today = datetime.now().date()
        records = self.get_attendance_records()
        return [r for r in records if r['Date'] == str(today)]