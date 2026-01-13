#!/usr/bin/env python3
"""
Shadow Syndicate CTF - Team CHARLIE Challenge
Telnet server simulating a backdoored system
"""

import socket
import threading

# Valid credentials (found in PCAP)
VALID_USER = "mwebb"
VALID_PASS = "br34ch3r_b4ckd00r"

# Command sequence that must be followed to reveal the flag
# These are the commands The Breacher runs to verify access
REQUIRED_SEQUENCE = ["whoami", "id", "uname -a", "cat /etc/shadow-ops/.classified"]

# Fake file system responses
FILESYSTEM = {
    "whoami": "mwebb",
    "id": "uid=1001(mwebb) gid=1001(mwebb) groups=1001(mwebb),27(sudo),1002(shadow-ops)",
    "pwd": "/home/mwebb",
    "uname -a": "Linux nexgen-dev01 5.4.0-42-generic #46-Ubuntu SMP x86_64 GNU/Linux",
    "hostname": "nexgen-dev01",
    "ls": "Documents  Downloads  .bashrc  .profile",
    "ls -la": """total 32
drwxr-xr-x 4 mwebb mwebb 4096 Jan 10 14:23 .
drwxr-xr-x 3 root  root  4096 Jan  5 09:15 ..
-rw-r--r-- 1 mwebb mwebb  220 Jan  5 09:15 .bash_logout
-rw-r--r-- 1 mwebb mwebb 3771 Jan  5 09:15 .bashrc
drwxr-xr-x 2 mwebb mwebb 4096 Jan  8 11:30 Documents
drwxr-xr-x 2 mwebb mwebb 4096 Jan  7 16:45 Downloads
-rw-r--r-- 1 mwebb mwebb  807 Jan  5 09:15 .profile""",
    "ls /etc": """passwd
shadow
hosts
hostname
resolv.conf
shadow-ops""",
    "ls -la /etc/shadow-ops": """total 12
drwxr-x--- 2 root shadow-ops 4096 Jan 10 14:20 .
drwxr-xr-x 4 root root       4096 Jan  5 09:15 ..
-r-------- 1 root shadow-ops 2048 Jan 10 14:20 .classified""",
    "cat /etc/passwd": """root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
mwebb:x:1001:1001:Marcus Webb:/home/mwebb:/bin/bash""",
    "uptime": " 14:30:22 up 47 days, 3:15, 1 user, load average: 0.08, 0.03, 0.01",
    "date": "Mon Jan 13 14:30:25 UTC 2025",
    "ps aux": """USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root         1  0.0  0.1  16848  3456 ?        Ss   Dec25   0:03 /sbin/init
mwebb     1234  0.0  0.0  18520  2100 pts/0    Ss   14:25   0:00 -bash
mwebb     1256  0.0  0.0  15984  1024 pts/0    R+   14:30   0:00 ps aux""",
    "netstat -an": """Active Internet connections (servers and established)
Proto Recv-Q Send-Q Local Address           Foreign Address         State
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN
tcp        0      0 0.0.0.0:23              0.0.0.0:*               LISTEN
tcp        0      0 10.0.0.15:23            10.0.0.100:54321        ESTABLISHED""",
}

# The flag - only revealed after correct sequence
FLAG_CONTENT = """
═══════════════════════════════════════════════════════════════
              SHADOW SYNDICATE - CLASSIFIED INTEL
═══════════════════════════════════════════════════════════════

AGENT IDENTIFICATION CONFIRMED
------------------------------
Codename:    The Breacher
Real Name:   Marcus Webb
Origin:      Austin, Texas, USA
Role:        Initial access and persistent backdoor operations
Status:      ACTIVE

PASSWORD FRAGMENT #3 OF 5:
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                    SHADOW{D1C4T}                            │
│                                                             │
│         This is fragment 3 of 5. Combine all               │
│         fragments in order to unlock the final             │
│         decryption key.                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘

OPERATIONAL NOTES:
- Marcus Webb, age 29, former penetration tester
- Specializes in finding forgotten/legacy systems
- Maintains backdoor access to 12+ compromised networks
- NexGen breach: exploited unpatched Telnet service

COMPROMISED SYSTEMS LOG:
- nexgen-dev01.internal (this system) - Telnet backdoor
- nexgen-files.internal - SMB weak credentials
- nexgen-backup.internal - Default admin password

The Coordinator (Viktor Petrov) assigns targets.
The Smuggler (Nina Chen) retrieves what Marcus finds.

Remember: The truth is in the packets.

═══════════════════════════════════════════════════════════════
"""


class TelnetServer:
    def __init__(self, host='0.0.0.0', port=2323):
        self.host = host
        self.port = port

    def handle_client(self, conn, addr):
        print(f"[TELNET] Connection from {addr}")

        # Send banner
        conn.send(b"\r\n")
        conn.send(b"NexGen Industries Development Server\r\n")
        conn.send(b"nexgen-dev01 login: ")

        authenticated = False
        username = None
        command_history = []

        # State machine for login
        state = "username"

        buffer = ""

        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    break

                # Handle telnet negotiations (ignore them)
                text = ""
                i = 0
                while i < len(data):
                    if data[i] == 0xff:  # IAC
                        i += 3  # Skip IAC + command + option
                        continue
                    if data[i] == 0x00:  # NULL
                        i += 1
                        continue
                    text += chr(data[i])
                    i += 1

                buffer += text

                # Process complete lines
                while '\r' in buffer or '\n' in buffer:
                    # Find line ending
                    end_idx = -1
                    for i, c in enumerate(buffer):
                        if c in '\r\n':
                            end_idx = i
                            break

                    if end_idx == -1:
                        break

                    line = buffer[:end_idx].strip()
                    buffer = buffer[end_idx+1:].lstrip('\r\n')

                    if state == "username":
                        username = line
                        state = "password"
                        conn.send(b"Password: ")

                    elif state == "password":
                        if username == VALID_USER and line == VALID_PASS:
                            authenticated = True
                            state = "shell"
                            conn.send(b"\r\n")
                            conn.send(b"Last login: Mon Jan 13 09:15:22 2025 from 10.0.0.100\r\n")
                            conn.send(b"mwebb@nexgen-dev01:~$ ")
                        else:
                            conn.send(b"\r\nLogin incorrect\r\n")
                            conn.send(b"nexgen-dev01 login: ")
                            state = "username"

                    elif state == "shell":
                        if not line:
                            conn.send(b"mwebb@nexgen-dev01:~$ ")
                            continue

                        cmd = line.strip()

                        if cmd == "exit" or cmd == "logout":
                            conn.send(b"logout\r\n")
                            conn.close()
                            return

                        # Track command history
                        command_history.append(cmd)

                        # Check if this is the classified file request
                        if cmd == "cat /etc/shadow-ops/.classified":
                            # Check if they followed the correct sequence
                            if self._check_sequence(command_history):
                                conn.send(FLAG_CONTENT.encode() + b"\r\n")
                            else:
                                conn.send(b"cat: /etc/shadow-ops/.classified: Permission denied\r\n")
                                conn.send(b"[HINT: The Breacher always follows a specific routine...]\r\n")

                        elif cmd in FILESYSTEM:
                            conn.send(FILESYSTEM[cmd].encode() + b"\r\n")

                        elif cmd.startswith("cd "):
                            conn.send(b"")  # Silent success

                        elif cmd.startswith("echo "):
                            conn.send(cmd[5:].encode() + b"\r\n")

                        elif cmd == "help":
                            conn.send(b"Available commands: ls, cat, pwd, whoami, id, uname, ps, netstat, date, uptime, exit\r\n")

                        else:
                            conn.send(f"-bash: {cmd.split()[0]}: command not found\r\n".encode())

                        conn.send(b"mwebb@nexgen-dev01:~$ ")

            except Exception as e:
                print(f"[TELNET] Error: {e}")
                break

        conn.close()
        print(f"[TELNET] Connection closed from {addr}")

    def _check_sequence(self, history):
        """Check if the required commands were executed in order before the cat command"""
        # The first 3 commands must appear in order before the cat command
        prereq_commands = REQUIRED_SEQUENCE[:-1]  # whoami, id, uname -a
        prereq_idx = 0

        for cmd in history[:-1]:  # Check all commands except the final cat
            if prereq_idx < len(prereq_commands):
                if cmd == prereq_commands[prereq_idx]:
                    prereq_idx += 1

        # All 3 prerequisite commands must have been found in order
        return prereq_idx >= len(prereq_commands)

    def start(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((self.host, self.port))
        server.listen(5)
        print(f"[TELNET] Server listening on {self.host}:{self.port}")

        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=self.handle_client, args=(conn, addr))
            thread.start()


if __name__ == "__main__":
    print("=" * 60)
    print("  Shadow Syndicate CTF - Team CHARLIE Telnet Server")
    print("  The Breacher's Backdoor")
    print("=" * 60)

    server = TelnetServer()
    server.start()
