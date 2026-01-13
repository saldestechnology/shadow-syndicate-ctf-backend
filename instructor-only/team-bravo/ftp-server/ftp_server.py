#!/usr/bin/env python3
"""
Shadow Syndicate CTF - Team BRAVO Challenge
FTP Server for the smuggler challenge
"""

from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer
import os

# Valid credentials (found in PCAP)
VALID_USER = "n.chen"
VALID_PASS = "smuggl3r_ftw!"

# FTP root directory
FTP_ROOT = "/ftp"

def setup_files():
    """Create the file structure for the challenge"""

    # Ensure directories exist
    for subdir in ["public", "incoming", "outgoing", ".hidden"]:
        os.makedirs(os.path.join(FTP_ROOT, subdir), exist_ok=True)

    # Public decoy files
    public_readme = """
╔═══════════════════════════════════════════════════════════════╗
║           SHADOW SYNDICATE - PUBLIC FILE SERVER               ║
╚═══════════════════════════════════════════════════════════════╝

Welcome to the public file repository.
Nothing to see here. Move along.

- Management
"""
    with open(os.path.join(FTP_ROOT, "public", "README.txt"), "w") as f:
        f.write(public_readme)

    # Incoming - fake stolen data
    incoming_manifest = """INCOMING TRANSFER MANIFEST
==========================
Date: 2025-01-10
Files pending processing: 3
Status: Awaiting pickup

[This is a decoy directory]
"""
    with open(os.path.join(FTP_ROOT, "incoming", "manifest.txt"), "w") as f:
        f.write(incoming_manifest)

    # Outgoing - fake packaged data
    outgoing_log = """OUTGOING TRANSFER LOG
=====================
Transfer ID: TRX-2025-0042
Destination: [REDACTED]
Status: Completed

[This is a decoy directory]
"""
    with open(os.path.join(FTP_ROOT, "outgoing", "transfer_log.txt"), "w") as f:
        f.write(outgoing_log)

    # Hidden directory - THE FLAG
    intel_file = """
═══════════════════════════════════════════════════════════════
              SHADOW SYNDICATE - CLASSIFIED INTEL
═══════════════════════════════════════════════════════════════

AGENT IDENTIFICATION CONFIRMED
------------------------------
Codename:    The Smuggler
Real Name:   Nina Chen
Origin:      Shanghai, China (now based in Singapore)
Role:        Data exfiltration and asset transfer
Status:      ACTIVE

PASSWORD FRAGMENT #2 OF 5:
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                    SHADOW{W_SYN}                            │
│                                                             │
│         This is fragment 2 of 5. Combine all               │
│         fragments in order to unlock the final             │
│         decryption key.                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘

OPERATIONAL NOTES:
- Nina Chen, age 34, former corporate espionage specialist
- Expertise in secure data transfer and dead drop operations
- Manages network of FTP servers across Southeast Asia
- Primary handler for NexGen stolen data

EXFILTRATION RECORDS (PARTIAL):
- 2025-01-05: nexgen_ai_research_v3.7z (47.2 GB)
- 2025-01-06: prototype_schematics.tar.gz (12.8 GB)
- 2025-01-08: employee_database.sql.enc (2.1 GB)

The Coordinator (Viktor Petrov) provides transfer instructions.
The Kingpin handles buyer negotiations.

Remember: The truth is in the packets.

═══════════════════════════════════════════════════════════════
"""
    with open(os.path.join(FTP_ROOT, ".hidden", "intel.txt"), "w") as f:
        f.write(intel_file)

    # Also add a hint file in hidden
    hint = """
If you found this directory, you're on the right track.
Look for the intel file.
"""
    with open(os.path.join(FTP_ROOT, ".hidden", ".hint"), "w") as f:
        f.write(hint)


def main():
    print("=" * 60)
    print("  Shadow Syndicate CTF - Team BRAVO FTP Server")
    print("  The Smuggler's Dead Drop")
    print("=" * 60)

    # Setup files
    setup_files()

    # Configure authorization
    authorizer = DummyAuthorizer()
    authorizer.add_user(VALID_USER, VALID_PASS, FTP_ROOT, perm="elradfmw")

    # Configure handler
    handler = FTPHandler
    handler.authorizer = authorizer
    handler.passive_ports = range(21000, 21011)
    handler.banner = "Shadow Syndicate FTP - Dead Drop Server"

    # Start server
    server = FTPServer(("0.0.0.0", 2121), handler)
    print(f"[FTP] Server listening on 0.0.0.0:2121")
    print(f"[FTP] Passive ports: 21000-21010")

    server.serve_forever()


if __name__ == "__main__":
    main()
