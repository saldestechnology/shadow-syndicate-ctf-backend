# Team CHARLIE - Telnet Challenge
# The Breacher - Marcus Webb
FROM python:3.11-slim

WORKDIR /app

# Copy server script
COPY telnet-server/telnet_server.py /app/

# Expose telnet port
EXPOSE 2323

CMD ["python", "/app/telnet_server.py"]
