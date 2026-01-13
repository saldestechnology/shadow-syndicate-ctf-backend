# Team BRAVO - FTP Challenge
# The Smuggler - Nina Chen
FROM python:3.11-slim

WORKDIR /app

# Install pyftpdlib
RUN pip install pyftpdlib

# Create FTP directory structure
RUN mkdir -p /ftp/public /ftp/incoming /ftp/outgoing /ftp/.hidden

# Copy files
COPY ftp-server/ftp_server.py /app/
COPY ftp-server/files/ /ftp/

# Expose FTP ports
EXPOSE 2121 21000-21010

CMD ["python", "/app/ftp_server.py"]
