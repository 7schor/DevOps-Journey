# Use official Python image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy project files into container
COPY requirements.txt .
RUN pip install --no-cache-dir  -r requirements.txt

COPY app.py .


# Run the app
CMD ["python", "app.py"]
