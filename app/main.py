
import os

from fastapi import FastAPI

app = FastAPI(
    title="IDP Sample Service",
    description="A simple application for the Internal Developer Platform capstone",
    version="1.0.0",
)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "")


@app.get("/")
def root():
    return {
        "message": "Welcome to the IDP Sample Service! Rollout test 2"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/version")
def version():
    return {
        "application": "idp-sample-service",
        "version": APP_VERSION
    }


@app.get("/secret-status")
def secret_status():
    return {
        "secret_configured": bool(APP_SECRET_KEY),
        "secret_length": len(APP_SECRET_KEY),
    }