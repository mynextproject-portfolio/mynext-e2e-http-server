from fastapi import FastAPI, HTTPException
import asyncio

app = FastAPI()


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/api/status")
def status():
    """Status endpoint with version information."""
    return {"status": "healthy", "version": "1.0.0"}


@app.get("/api/error")
def error():
    """Endpoint that always returns a 500 error."""
    raise HTTPException(status_code=500, detail="Internal error")


@app.get("/api/slow")
async def slow():
    """Endpoint that delays 5 seconds before responding."""
    await asyncio.sleep(5)
    return {"status": "slow"}

