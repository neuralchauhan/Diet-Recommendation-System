# Use official full Python image instead of Alpine for easier compatibility
FROM python:3.10.8

# Set working directory
WORKDIR /app/backend

# Copy requirements early to leverage cache
COPY FastAPI_Backend/requirements.txt ./requirements.txt

# Upgrade pip and install essential Python packaging tools
RUN pip install --upgrade pip setuptools wheel

# Install project dependencies
RUN pip install -r requirements.txt

# Copy backend application code and dataset
COPY FastAPI_Backend ./
COPY Data /app/Data

# Expose port
EXPOSE 8080

# Start the FastAPI app with auto-reload
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080", "--reload"]
