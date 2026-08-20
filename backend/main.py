from fastapi import FastAPI
import redis
import psycopg2
import os

app = FastAPI(title="Pro Containerized Task Platform API")

# Fetch environment variables injected by Docker with default fallbacks
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "app_db")
DB_USER = os.getenv("DB_USER", "app_user")
DB_PASS = os.getenv("DB_PASSWORD", "app_pass")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Production-Grade Task Platform"}

# Dynamic health check endpoint leveraged by Docker orchestration
@app.get("/healthz")
def health_check():
    redis_status = "Unhealthy"
    db_status = "Unhealthy"

    # 1. Test Redis connectivity with a strict 2-second timeout
    try:
        r = redis.Redis(host=REDIS_HOST, port=6379, socket_connect_timeout=2)
        if r.ping():
            redis_status = "Healthy"
    except Exception:
        pass

    # 2. Test PostgreSQL connectivity with a strict 2-second timeout
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS, connect_timeout=2
        )
        conn.close()
        db_status = "Healthy"
    except Exception:
        pass

    # If all internal dependencies are functional, return HTTP 200 OK
    if redis_status == "Healthy" and db_status == "Healthy":
        return {"status": "OK", "redis": redis_status, "database": db_status}
    
    # If any backend service is down, return HTTP 500 to alert Docker engine
    return {"status": "Degraded", "redis": redis_status, "database": db_status}, 500

