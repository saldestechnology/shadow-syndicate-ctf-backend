#!/usr/bin/env python3
"""
Shadow Syndicate CTF - Team ALPHA Challenge
Simple POP3 server for the mail challenge
"""

import asyncio
import socket
import threading
import base64

# Valid credentials (found in PCAP)
VALID_USER = "v.petrov"
VALID_PASS = "c00rd1nat0r_2025"

# Mailbox messages
MESSAGES = [
    {
        "from": "kingpin@shadowsyndicate.net",
        "to": "coordinator@shadowsyndicate.net",
        "subject": "Operation Status Update Required",
        "body": """Viktor,

I need a full status report on Operation NexGen by end of week.

Confirm the following:
- Nina has the package ready for transfer
- Marcus maintains the backdoor access
- Yuki's tunnel is operational for emergency comms

The buyer is getting impatient. We can't afford delays.

- A.V.

P.S. Remember, all sensitive comms through the web portal only.
"""
    },
    {
        "from": "breacher@shadowsyndicate.net",
        "to": "coordinator@shadowsyndicate.net",
        "subject": "RE: Backdoor Status",
        "body": """Petrov,

Backdoor is stable. Checked in yesterday, no detection.
The NexGen admins still haven't patched that telnet service.
Amateurs.

- M.W.
"""
    },
    {
        "from": "coordinator@shadowsyndicate.net",
        "to": "syndicate-internal@shadowsyndicate.net",
        "subject": "CLASSIFIED - Your Fragment",
        "body": """
═══════════════════════════════════════════════════════════════
              SHADOW SYNDICATE - CLASSIFIED INTEL
═══════════════════════════════════════════════════════════════

AGENT IDENTIFICATION CONFIRMED
------------------------------
Codename:    The Coordinator
Real Name:   Viktor Petrov
Origin:      St. Petersburg, Russia
Role:        Operations coordination and member communication
Status:      ACTIVE

PASSWORD FRAGMENT #1 OF 5:
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                    SHADOW{SH4D0}                            │
│                                                             │
│         This is fragment 1 of 5. Combine all               │
│         fragments in order to unlock the final             │
│         decryption key.                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘

OPERATIONAL NOTES:
- Viktor Petrov, age 42, former FSB signals intelligence
- Recruited by The Kingpin in 2019
- Handles all syndicate internal communications
- Uses email for coordination, avoids direct operations

Remember: The truth is in the packets.

═══════════════════════════════════════════════════════════════
"""
    }
]

class POP3Server:
    def __init__(self, host='0.0.0.0', port=1100):
        self.host = host
        self.port = port

    def handle_client(self, conn, addr):
        print(f"[POP3] Connection from {addr}")

        conn.send(b"+OK Shadow Syndicate Mail Server ready\r\n")

        authenticated = False
        username = None

        while True:
            try:
                data = conn.recv(1024).decode('utf-8').strip()
                if not data:
                    break

                parts = data.split(' ', 1)
                cmd = parts[0].upper()
                arg = parts[1] if len(parts) > 1 else ""

                if cmd == "USER":
                    username = arg
                    conn.send(b"+OK User accepted\r\n")

                elif cmd == "PASS":
                    if username == VALID_USER and arg == VALID_PASS:
                        authenticated = True
                        conn.send(b"+OK Authentication successful\r\n")
                    else:
                        conn.send(b"-ERR Authentication failed\r\n")

                elif cmd == "STAT":
                    if authenticated:
                        total_size = sum(len(self._format_message(m)) for m in MESSAGES)
                        conn.send(f"+OK {len(MESSAGES)} {total_size}\r\n".encode())
                    else:
                        conn.send(b"-ERR Not authenticated\r\n")

                elif cmd == "LIST":
                    if authenticated:
                        conn.send(f"+OK {len(MESSAGES)} messages\r\n".encode())
                        for i, msg in enumerate(MESSAGES, 1):
                            size = len(self._format_message(msg))
                            conn.send(f"{i} {size}\r\n".encode())
                        conn.send(b".\r\n")
                    else:
                        conn.send(b"-ERR Not authenticated\r\n")

                elif cmd == "RETR":
                    if authenticated:
                        try:
                            msg_num = int(arg)
                            if 1 <= msg_num <= len(MESSAGES):
                                msg = self._format_message(MESSAGES[msg_num - 1])
                                conn.send(f"+OK {len(msg)} octets\r\n".encode())
                                conn.send(msg.encode())
                                conn.send(b"\r\n.\r\n")
                            else:
                                conn.send(b"-ERR No such message\r\n")
                        except ValueError:
                            conn.send(b"-ERR Invalid message number\r\n")
                    else:
                        conn.send(b"-ERR Not authenticated\r\n")

                elif cmd == "QUIT":
                    conn.send(b"+OK Goodbye\r\n")
                    break

                elif cmd == "NOOP":
                    conn.send(b"+OK\r\n")

                elif cmd == "CAPA":
                    conn.send(b"+OK Capability list follows\r\n")
                    conn.send(b"USER\r\n")
                    conn.send(b".\r\n")

                else:
                    conn.send(b"-ERR Unknown command\r\n")

            except Exception as e:
                print(f"[POP3] Error: {e}")
                break

        conn.close()
        print(f"[POP3] Connection closed from {addr}")

    def _format_message(self, msg):
        return f"""From: {msg['from']}
To: {msg['to']}
Subject: {msg['subject']}

{msg['body']}"""

    def start(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((self.host, self.port))
        server.listen(5)
        print(f"[POP3] Server listening on {self.host}:{self.port}")

        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=self.handle_client, args=(conn, addr))
            thread.start()


class SMTPServer:
    """Minimal SMTP server that accepts connections but isn't needed for the challenge"""
    def __init__(self, host='0.0.0.0', port=2525):
        self.host = host
        self.port = port

    def handle_client(self, conn, addr):
        print(f"[SMTP] Connection from {addr}")
        conn.send(b"220 Shadow Syndicate SMTP Ready\r\n")

        while True:
            try:
                data = conn.recv(1024).decode('utf-8').strip()
                if not data:
                    break

                cmd = data.split(' ')[0].upper()

                if cmd == "EHLO" or cmd == "HELO":
                    conn.send(b"250 Hello\r\n")
                elif cmd == "QUIT":
                    conn.send(b"221 Bye\r\n")
                    break
                else:
                    conn.send(b"502 Command not implemented\r\n")

            except:
                break

        conn.close()

    def start(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((self.host, self.port))
        server.listen(5)
        print(f"[SMTP] Server listening on {self.host}:{self.port}")

        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=self.handle_client, args=(conn, addr))
            thread.start()


if __name__ == "__main__":
    print("=" * 60)
    print("  Shadow Syndicate CTF - Team ALPHA Mail Server")
    print("  The Coordinator's Communication Hub")
    print("=" * 60)

    # Start both servers
    pop3 = POP3Server()
    smtp = SMTPServer()

    pop3_thread = threading.Thread(target=pop3.start)
    smtp_thread = threading.Thread(target=smtp.start)

    pop3_thread.start()
    smtp_thread.start()

    pop3_thread.join()
    smtp_thread.join()
