from flask import Flask
from prometheus_client import Counter, Histogram
import time

# Initialize Flask app
app = Flask(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds',
    'HTTP request latency',
    ['endpoint']
)

# Middleware for monitoring
@app.before_request
def before_request():
    request.start_time = time.time()

@app.after_request
def after_request(response):
    # Record request count
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.path,
        status=response.status_code
    ).inc()
    
    # Record request latency
    if hasattr(request, 'start_time'):
        REQUEST_LATENCY.labels(
            endpoint=request.path
        ).observe(time.time() - request.start_time)
    
    return response

# Import routes after app initialization
from app import routes 