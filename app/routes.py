from flask import jsonify, request
from app import app, REQUEST_COUNT, REQUEST_LATENCY
import time
import random

@app.route('/')
def home():
    return jsonify({
        'status': 'healthy',
        'message': 'Welcome to the Flask API'
    })

@app.route('/api/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': time.time()
    })

@app.route('/api/echo', methods=['POST'])
def echo():
    data = request.get_json()
    return jsonify({
        'message': 'Echo received',
        'data': data
    })

@app.route('/api/simulate-load')
def simulate_load():
    # Simulate some CPU work
    time.sleep(random.uniform(0.1, 0.5))
    return jsonify({
        'status': 'success',
        'message': 'Load simulation complete'
    })

@app.route('/metrics')
def metrics():
    from prometheus_client import generate_latest
    return generate_latest(), 200, {'Content-Type': 'text/plain'} 