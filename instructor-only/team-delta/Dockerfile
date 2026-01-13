# Team DELTA - DNS Challenge
# The Ghost - Yuki Tanaka
FROM python:3.11-slim

WORKDIR /app

# Install dnslib
RUN pip install dnslib

# Copy server script
COPY dns-server/dns_server.py /app/

# Expose DNS port
EXPOSE 5353/udp
EXPOSE 5353/tcp

CMD ["python", "/app/dns_server.py"]
