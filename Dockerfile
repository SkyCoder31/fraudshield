# Start with a lightweight Python Linux image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file first (for caching speed)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the API code and the Trained Model
COPY app.py .
COPY fraud_model.pkl .

# Expose the port the API runs on
EXPOSE 8000

# Command to start the server
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]