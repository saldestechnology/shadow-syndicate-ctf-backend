# Team ECHO - HTTP Challenge
# The Kingpin - Alexander Voss
FROM python:3.11-slim

WORKDIR /app

# Install Flask
RUN pip install flask

# Copy web application
COPY web-server/ /app/

# Expose HTTP port
EXPOSE 8080

CMD ["python", "/app/app.py"]
