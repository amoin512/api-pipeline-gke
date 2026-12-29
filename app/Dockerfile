# Official pthon runtime base image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy only dependencies first to leverage Docker cache
COPY requirements.txt .

# Install dependencies without cahcing pip archives
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on
EXPOSE 5000

# Define the command to run the application
CMD ["python", "main.py"]