# ============================================================================
# 🛰️ ORION API - Dockerfile
# ============================================================================
# This file tells Docker how to build your FastAPI container
# ============================================================================

# Use official Python image (slim version for smaller size)
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Install system dependencies
# curl is needed for health checks
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for Docker layer caching)
# This means if you only change code, dependencies won't reinstall
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy your application code
COPY ./app ./app

# Expose the port FastAPI runs on
EXPOSE 8000

# Command to run the application
# --host 0.0.0.0 makes it accessible from outside the container
# --reload enables auto-reload when code changes (dev mode)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
