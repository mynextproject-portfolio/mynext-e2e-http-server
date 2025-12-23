# mynext-e2e-http-server

> **Note for Users:** This is an internal repository used for E2E testing of the MyNextProject platform itself. If you're a student or user of the platform, you can safely ignore this repo. However, feel free to explore the code if you're curious about testing practices, and ask on our Discord if you'd like to learn more about how our testing infrastructure works!

## Purpose

This minimal FastAPI server is used for automated testing of the platform's evaluation infrastructure. It provides various HTTP endpoints to verify that our systems correctly handle different response scenarios.

## Endpoints

| Endpoint | Method | Response | Description |
|----------|--------|----------|-------------|
| `/health` | GET | `{"status": "ok"}` (200) | Health check endpoint |
| `/api/status` | GET | `{"status": "healthy", "version": "1.0.0"}` (200) | Status with version info |
| `/api/error` | GET | 500 error response | Always returns internal error |
| `/api/slow` | GET | `{"status": "slow"}` (200) | 5-second delay for timeout testing |

## Docker Build

```bash
# Build the development image
docker build --target development -t mynext-e2e-http-server:dev .

# Run the container
docker run -p 8000:8000 mynext-e2e-http-server:dev
```

## Local Testing

```bash
# Install dependencies
pip install -e ".[dev]"

# Run the server
uvicorn src.main:app --host 0.0.0.0 --port 8000

# Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/api/status
```

## Testing Endpoints

Once the server is running, you can test the endpoints:

```bash
# Health check (should return immediately)
curl http://localhost:8000/health

# Status endpoint
curl http://localhost:8000/api/status

# Error endpoint (will return 500)
curl http://localhost:8000/api/error

# Slow endpoint (will take 5 seconds)
curl http://localhost:8000/api/slow
```

