# Shadow Syndicate CTF - Operation Darknet Takedown

A narrative security analysis CTF exercise where 5 teams investigate a cyber crime ring by analyzing network traffic from different protocols.

## Story

NexGen Industries was hit by a $47 million data breach. The perpetrators - the **Shadow Syndicate** - communicated through multiple channels: email, FTP, telnet, DNS tunneling, and a web portal. Each team analyzes one channel to uncover credentials, access live systems, and identify syndicate members.

At the end, teams combine their findings to reveal the master password and take down the syndicate.

## Teams & Challenges

| Team | Protocol | Investigates | Syndicate Member |
|------|----------|--------------|------------------|
| ALPHA | SMTP/POP3 | Email communications | The Coordinator |
| BRAVO | FTP | Data exfiltration | The Smuggler |
| CHARLIE | Telnet | Backdoor access | The Breacher |
| DELTA | DNS | Covert tunneling | The Ghost |
| ECHO | HTTP | Command portal | The Kingpin |

## Directory Structure

```
shadow-syndicate-ctf/
├── README.md                 ← You are here
├── briefings/                ← Team briefing documents
├── student-packages/         ← Ready-to-distribute folders per team
├── shared/                   ← Final debrief worksheet
└── instructor-only/          ← ANSWERS - DO NOT SHARE
    ├── INSTRUCTOR_README.md  ← Full answer key
    ├── docker-compose.yml    ← Docker services
    ├── scripts/              ← PCAP generator
    └── team-*/               ← Server source code
```

## Quick Start (Instructor)

### 1. Generate PCAPs
```bash
cd instructor-only
pip install scapy
python scripts/generate_pcaps.py
```

### 2. Start Docker Services
```bash
cd instructor-only
docker-compose up -d --build
```

### 3. Prepare Student Packages
```bash
cd instructor-only

cp ../briefings/team-alpha-briefing.txt ../student-packages/team-alpha/
cp team-alpha/pcaps/smtp-capture.pcap ../student-packages/team-alpha/

cp ../briefings/team-bravo-briefing.txt ../student-packages/team-bravo/
cp team-bravo/pcaps/ftp-exfil.pcap ../student-packages/team-bravo/

cp ../briefings/team-charlie-briefing.txt ../student-packages/team-charlie/
cp team-charlie/pcaps/telnet-backdoor.pcap ../student-packages/team-charlie/

cp ../briefings/team-delta-briefing.txt ../student-packages/team-delta/
cp team-delta/pcaps/dns-tunnel.pcap ../student-packages/team-delta/

cp ../briefings/team-echo-briefing.txt ../student-packages/team-echo/
cp team-echo/pcaps/http-portal.pcap ../student-packages/team-echo/
```

### 4. Distribute to Students

Give each team **only their folder** from `student-packages/`:
- 1 briefing document (txt)
- 1 PCAP file

Plus network access to your machine running Docker.

## Services (Student Access)

| Team | Service | Port |
|------|---------|------|
| ALPHA | POP3 | localhost:1100 |
| BRAVO | FTP | localhost:2121 |
| CHARLIE | Telnet | localhost:2323 |
| DELTA | DNS | localhost:5354 |
| ECHO | HTTP | localhost:8080 |

## Exercise Flow

1. **Individual Phase**: Each team analyzes their PCAP, extracts credentials, accesses their Docker service, and retrieves their flag + syndicate member identity

2. **Collaboration Phase**: Teams meet, share their password fragments and member identities, combine everything using `shared/final-challenge/FINAL_DEBRIEF.txt`

3. **Solution**: Master password is `SH4D0W_SYND1C4T3_CTF_2025`

## What Students Learn

- Wireshark/packet analysis fundamentals
- Protocol-specific analysis (SMTP, FTP, Telnet, DNS, HTTP)
- Credential extraction from network traffic
- Base64 decoding
- Connecting to network services via CLI

## Security Notice

**NEVER give students access to:**
- This repository
- The `instructor-only/` directory
- Any server source code
- The INSTRUCTOR_README.md (contains all answers)

## Full Documentation

See `instructor-only/INSTRUCTOR_README.md` for complete answer key and troubleshooting.
