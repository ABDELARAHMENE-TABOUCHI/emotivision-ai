from pathlib import Path
from threading import Lock
import time
import cv2
import numpy as np
from flask import Flask, render_template, request, jsonify
from tensorflow.keras.models import load_model

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
LABELS = ['Angry','Disgust','Fear','Happy','Sad','Surprise','Neutral']
lock = Lock()
cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
try:
    model = load_model(ROOT / 'best_model_stable.keras', compile=False)
except Exception as exc:
    print('Model loading failed:', exc)
    model = None

@app.get('/')
def index():
    return render_template('index.html')

@app.get('/status')
def status():
    return jsonify(ready=model is not None)

@app.post('/predict')
def predict():
    start = time.perf_counter()
    if model is None:
        return jsonify(error='Model unavailable. Check the server console.'), 503
    file = request.files.get('file')
    if not file:
        return jsonify(error='No image supplied.'), 400
    try:
        img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            return jsonify(error='Invalid image.'), 400
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        h, w = gray.shape
        with lock:
            faces = cascade.detectMultiScale(gray, 1.1, 4, minSize=(30,30))
            if len(faces) == 0:
                return jsonify(detected=False, latency=round((time.perf_counter()-start)*1000))
            x,y,bw,bh = map(int,max(faces,key=lambda f:f[2]*f[3]))
            face = cv2.resize(gray[y:y+bh,x:x+bw], (48,48)).astype('float32') / 255.0
            scores = np.asarray(model(face[None,:,:,None], training=False))[0]
        return jsonify(detected=True, box=[x/w,y/h,bw/w,bh/h], scores=[float(v) for v in scores], labels=LABELS, latency=round((time.perf_counter()-start)*1000))
    except Exception as exc:
        app.logger.exception('Prediction failed')
        return jsonify(error='Prediction failed. Check the server console.'), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, threaded=True)
