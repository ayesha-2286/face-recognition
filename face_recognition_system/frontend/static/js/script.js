// CNN Based Face Recognition System - JavaScript

let stream = null;
let capturedImages = [];

// ============ REGISTRATION FUNCTIONS ============

async function startCamera() {
    try {
        stream = await navigator.mediaDevices.getUserMedia({ video: true });
        const video = document.getElementById('video');
        if (video) {
            video.srcObject = stream;
            video.style.display = 'block';
            document.getElementById('captureBtn').disabled = false;
            showMessage('Camera started successfully!', 'success');
        }
    } catch (error) {
        showMessage('Camera error: ' + error.message, 'danger');
    }
}

function captureImage() {
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const context = canvas.getContext('2d');
    
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    
    const imageData = canvas.toDataURL('image/jpeg');
    capturedImages.push(imageData);
    
    const progress = (capturedImages.length / 30) * 100;
    const progressBar = document.getElementById('progress-bar');
    const progressText = document.getElementById('progress-text');
    
    if (progressBar) progressBar.style.width = progress + '%';
    if (progressText) progressText.innerText = Math.round(progress) + '%';
    
    if (capturedImages.length >= 30) {
        document.getElementById('captureBtn').disabled = true;
        document.getElementById('saveBtn').disabled = false;
        showMessage('Captured 30 images! Click Save to register.', 'success');
    }
}

async function saveImages() {
    const name = document.getElementById('name').value;
    if (!name) {
        showMessage('Please enter your name', 'danger');
        return;
    }
    
    if (capturedImages.length < 10) {
        showMessage('Please capture at least 10 images', 'danger');
        return;
    }
    
    showMessage('Saving images...', 'info');
    
    try {
        const response = await fetch('/api/register_face', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name: name, images: capturedImages })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showMessage('Registration successful! Go to Training page.', 'success');
            setTimeout(() => {
                window.location.href = '/train';
            }, 2000);
        } else {
            showMessage('Error: ' + result.message, 'danger');
        }
    } catch (error) {
        showMessage('Network error: ' + error.message, 'danger');
    }
}

// ============ TRAINING FUNCTIONS ============

async function trainModel() {
    const trainBtn = document.getElementById('trainBtn');
    const resultDiv = document.getElementById('result');
    
    trainBtn.disabled = true;
    trainBtn.innerHTML = '<span class="spinner"></span> Training in progress...';
    resultDiv.innerHTML = '<div class="alert alert-info">🚀 Training started! This may take 3-5 minutes...</div>';
    
    try {
        const response = await fetch('/api/train_model', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        const result = await response.json();
        
        if (result.success) {
            resultDiv.innerHTML = `<div class="alert alert-success">
                ✅ ${result.message}<br>
                🎯 Accuracy: ${(result.accuracy * 100).toFixed(2)}%
            </div>`;
        } else {
            resultDiv.innerHTML = `<div class="alert alert-danger">❌ Error: ${result.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="alert alert-danger">❌ Network error: ${error.message}</div>`;
    }
    
    trainBtn.disabled = false;
    trainBtn.innerHTML = 'Start Training';
}

// ============ RECOGNITION FUNCTIONS ============

async function recognizeFace() {
    const video = document.getElementById('recognitionVideo');
    const canvas = document.getElementById('recognitionCanvas');
    const resultDiv = document.getElementById('recognitionResult');
    
    if (!video || !canvas) return;
    
    const context = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    
    const imageData = canvas.toDataURL('image/jpeg');
    
    resultDiv.innerHTML = '<div class="alert alert-info"><span class="spinner"></span> Recognizing...</div>';
    
    try {
        const response = await fetch('/api/recognize', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ image: imageData })
        });
        
        const result = await response.json();
        
        if (result.success) {
            resultDiv.innerHTML = `<div class="alert alert-success">
                <strong>✅ Recognized!</strong><br>
                👤 Name: ${result.name}<br>
                📊 Confidence: ${(result.confidence * 100).toFixed(2)}%<br>
                ${result.attendance_marked ? '📝 Attendance marked successfully!' : ''}
            </div>`;
        } else {
            resultDiv.innerHTML = `<div class="alert alert-danger">❌ ${result.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="alert alert-danger">❌ Error: ${error.message}</div>`;
    }
}

// ============ ATTENDANCE FUNCTIONS ============

async function loadAttendance() {
    const tbody = document.querySelector('#attendanceTable tbody');
    if (!tbody) return;
    
    tbody.innerHTML = '<tr><td colspan="4" class="text-center"><span class="spinner"></span> Loading...</td></tr>';
    
    try {
        const response = await fetch('/api/get_attendance');
        const data = await response.json();
        
        if (data.success && data.records.length > 0) {
            tbody.innerHTML = data.records.map(record => `
                <tr>
                    <td><strong>${record.Name}</strong></td>
                    <td>${record.Date}</td>
                    <td>${record.Time}</td>
                    <td>${record.Timestamp}</td>
                </tr>
            `).join('');
        } else {
            tbody.innerHTML = '<tr><td colspan="4" style="text-align: center;">No attendance records found</td></tr>';
        }
    } catch (error) {
        tbody.innerHTML = '<tr><td colspan="4" style="text-align: center;">Error loading records</td></tr>';
    }
}

// ============ LOAD REGISTERED FACES ============

async function loadRegisteredFaces() {
    const container = document.getElementById('facesList');
    if (!container) return;
    
    try {
        const response = await fetch('/api/get_faces');
        const data = await response.json();
        
        if (data.success && data.faces.length > 0) {
            container.innerHTML = data.faces.map(face => 
                `<span class="badge">👤 ${face}</span>`
            ).join('');
        } else {
            container.innerHTML = '<p style="color: #666;">No faces registered yet. Please register first.</p>';
        }
    } catch (error) {
        container.innerHTML = '<p style="color: red;">Error loading faces</p>';
    }
}

// ============ UTILITY FUNCTIONS ============

function showMessage(message, type) {
    const msgDiv = document.getElementById('statusMessage');
    if (msgDiv) {
        msgDiv.className = `alert alert-${type}`;
        msgDiv.innerHTML = message;
        msgDiv.style.display = 'block';
        setTimeout(() => {
            msgDiv.style.display = 'none';
        }, 3000);
    } else {
        alert(message);
    }
}

function stopCamera() {
    if (stream) {
        stream.getTracks().forEach(track => track.stop());
        stream = null;
    }
}

// ============ MODAL HANDLERS ============

function initRecognitionModal() {
    const modal = document.getElementById('recognitionModal');
    if (modal) {
        modal.addEventListener('show.bs.modal', async () => {
            try {
                const newStream = await navigator.mediaDevices.getUserMedia({ video: true });
                const video = document.getElementById('recognitionVideo');
                if (video) video.srcObject = newStream;
                stream = newStream;
            } catch (error) {
                showMessage('Camera error: ' + error.message, 'danger');
            }
        });
        
        modal.addEventListener('hidden.bs.modal', () => {
            if (stream) {
                stream.getTracks().forEach(track => track.stop());
                stream = null;
            }
        });
    }
}

// ============ PAGE LOAD INITIALIZATION ============

document.addEventListener('DOMContentLoaded', () => {
    // Check which page we're on
    if (document.getElementById('attendanceTable')) {
        loadAttendance();
        setInterval(loadAttendance, 30000); // Auto refresh every 30 seconds
    }
    
    if (document.getElementById('facesList')) {
        loadRegisteredFaces();
    }
    
    initRecognitionModal();
    
    // Auto-stop camera when leaving register page
    window.addEventListener('beforeunload', () => {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
        }
    });
});