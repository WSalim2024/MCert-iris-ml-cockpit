# Dockerfile
# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy current directory contents into the container
COPY . /app

# Install dependencies (inline to keep it simple for this demo)
RUN pip install scikit-learn joblib flask numpy

# Expose port 80
EXPOSE 80

# Run the application
CMD ["python", "serve_model.py"]