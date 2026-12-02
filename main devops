"""
Cloud-Native Distributed Application

Main FastAPI Backend

Features:
- REST API
- Health monitoring
- Application status
- System information
- Redis connectivity check
- Basic service monitoring
"""

import os
import platform
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

import redis


# =====================================
# APPLICATION CONFIGURATION
# =====================================

APP_NAME = "Cloud Native Distributed API"

APP_VERSION = "1.0.0"

APP_ENV = os.getenv(
    "APP_ENV",
    "development"
)

REDIS_HOST = os.getenv(
    "REDIS_HOST",
    "localhost"
)

REDIS_PORT = int(
    os.getenv("REDIS_PORT", "6379")
)


# =====================================
# INITIALIZE FASTAPI
# =====================================

app = FastAPI(
    title=APP_NAME,
    description=(
        "Cloud-native distributed application "
        "with automated deployment infrastructure."
    ),
    version=APP_VERSION
)


# =====================================
# CORS CONFIGURATION
# =====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


# =====================================
# REDIS CONNECTION
# =====================================

def get_redis_client():

    return redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        decode_responses=True,
        socket_connect_timeout=2
    )


# =====================================
# ROOT ENDPOINT
# =====================================

@app.get("/")
async def root():

    return {
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
        "status": "running",
        "message": "Welcome to Cloud Native API"
    }


# =====================================
# HEALTH CHECK
# =====================================

@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


# =====================================
# APPLICATION STATUS
# =====================================

@app.get("/status")
async def application_status():

    return {
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
        "status": "operational",
        "python_version": platform.python_version(),
        "platform": platform.system(),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


# =====================================
# REDIS STATUS
# =====================================

@app.get("/redis-status")
async def redis_status():

    try:

        client = get_redis_client()

        client.ping()

        return {
            "redis": "connected",
            "status": "healthy"
        }

    except redis.RedisError:

        raise HTTPException(
            status_code=503,
            detail="Redis service unavailable"
        )


# =====================================
# DISTRIBUTED CACHE ENDPOINT
# =====================================

@app.post("/cache/{key}/{value}")
async def set_cache(key: str, value: str):

    try:

        client = get_redis_client()

        client.set(
            key,
            value,
            ex=3600
        )

        return {
            "message": "Cache value stored",
            "key": key,
            "value": value
        }

    except redis.RedisError:

        raise HTTPException(
            status_code=503,
            detail="Redis service unavailable"
        )


# =====================================
# RETRIEVE CACHE
# =====================================

@app.get("/cache/{key}")
async def get_cache(key: str):

    try:

        client = get_redis_client()

        value = client.get(key)

        if value is None:

            raise HTTPException(
                status_code=404,
                detail="Cache key not found"
            )

        return {
            "key": key,
            "value": value
        }

    except redis.RedisError:

        raise HTTPException(
            status_code=503,
            detail="Redis service unavailable"
        )


# =====================================
# APPLICATION METRICS
# =====================================

@app.get("/metrics")
async def metrics():

    return {
        "application": APP_NAME,
        "environment": APP_ENV,
        "uptime_status": "running",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


# =====================================
# APPLICATION STARTUP
# =====================================

@app.on_event("startup")
async def startup_event():

    print(
        f"{APP_NAME} started successfully."
    )


@app.on_event("shutdown")
async def shutdown_event():

    print(
        f"{APP_NAME} shutting down."
    )
