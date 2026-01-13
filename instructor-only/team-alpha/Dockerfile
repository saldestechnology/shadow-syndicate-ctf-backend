# Team ALPHA - SMTP/POP3 Challenge
# The Coordinator - Viktor Petrov
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install aiosmtpd

# Copy server scripts
COPY smtp-server/mail_server.py /app/
COPY smtp-server/mailbox/ /app/mailbox/

# Expose ports
EXPOSE 2525 1100

# Start the mail server
CMD ["python", "/app/mail_server.py"]
