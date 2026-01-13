# Shadow Syndicate CTF - Instructor Guide

## ⚠️ SECURITY WARNING

**THIS DIRECTORY CONTAINS ALL ANSWERS!**

Never give students access to:
- This file (answer key below)
- Any files in this `instructor-only/` directory
- The server source code (`team-*/`)
- The PCAP generator script

Students should ONLY receive:
- Their team's briefing document (from `../briefings/`)
- Their team's PCAP file (generated, then copied to `../student-packages/`)
- Network access to the running Docker services

---

## Operation Darknet Takedown

A narrative security analysis CTF exercise for 5 teams investigating a cyber crime ring.

---

## Quick Start

```bash
# 1. Navigate to this directory
cd instructor-only

# 2. Generate PCAP files
pip install scapy
python scripts/generate_pcaps.py

# 3. Build and start all Docker containers
docker-compose up -d --build

# 4. Verify all services are running
docker-compose ps

# 5. Copy PCAPs to student packages (see "Preparing Student Materials" below)
```

---

## Services Overview

| Team | Service | Port | Challenge |
|------|---------|------|-----------|
| ALPHA | POP3/SMTP | 1100/2525 | Email analysis |
| BRAVO | FTP | 2121 | FTP exfiltration |
| CHARLIE | Telnet | 2323 | Backdoor session replay |
| DELTA | DNS | 5354 | DNS tunneling |
| ECHO | HTTP | 8080 | Web portal login |

---

## Answer Key

### Credentials (found in PCAPs)

| Team | Username | Password |
|------|----------|----------|
| ALPHA | `v.petrov` | `c00rd1nat0r_2025` |
| BRAVO | `n.chen` | `smuggl3r_ftw!` |
| CHARLIE | `mwebb` | `br34ch3r_b4ckd00r` |
| DELTA | TXT record: `ghost_flag.shadowtunnel.net` | N/A |
| ECHO | `kingpin` | `v0ss_m4st3rm1nd` |

### Password Fragments

| Team | Fragment | Combined |
|------|----------|----------|
| ALPHA | `SH4D0` | |
| BRAVO | `W_SYN` | |
| CHARLIE | `D1C4T` | |
| DELTA | `3_CTF` | |
| ECHO | `_2025` | |

**Master Password:** `SH4D0W_SYND1C4T3_CTF_2025`

### Syndicate Members

| Codename | Real Name | Origin |
|----------|-----------|--------|
| The Coordinator | Viktor Petrov | St. Petersburg, Russia |
| The Smuggler | Nina Chen | Shanghai, China |
| The Breacher | Marcus Webb | Austin, Texas, USA |
| The Ghost | Yuki Tanaka | Tokyo, Japan |
| The Kingpin | Alexander Voss | Zurich, Switzerland |

### Final Answers

1. Master password: `SH4D0W_SYND1C4T3_CTF_2025`
2. The Kingpin: Alexander Voss
3. Target company: NexGen Industries
4. Value stolen: $47 million

---

## Creating PCAPs for Each Team

You need to create custom PCAP files containing the credentials. Here's how:

### Team ALPHA - SMTP PCAP

Use Wireshark to capture or create an SMTP session:

```
# The PCAP should contain:
# 1. SMTP AUTH LOGIN sequence
# 2. Base64 encoded credentials

# Base64 encode the credentials:
echo -n "v.petrov" | base64          # di5wZXRyb3Y=
echo -n "c00rd1nat0r_2025" | base64  # YzAwcmQxbmF0MHJfMjAyNQ==

# Create with scapy or capture real traffic
```

Create `team-alpha/pcaps/smtp-capture.pcap` containing:
- EHLO/HELO commands
- AUTH LOGIN sequence with base64 credentials
- Sample email content referencing other syndicate members

### Team BRAVO - FTP PCAP

```
# FTP credentials appear in cleartext:
USER n.chen
PASS smuggl3r_ftw!

# Show directory navigation to .hidden folder
CWD .hidden
RETR syndicate_intel.txt
```

Create `team-bravo/pcaps/ftp-exfil.pcap`

### Team CHARLIE - Telnet PCAP

```
# Telnet session showing:
login: mwebb
Password: br34ch3r_b4ckd00r

# Command sequence:
$ whoami
$ id
$ uname -a
$ cat /etc/shadow-ops/.classified
```

Create `team-charlie/pcaps/telnet-backdoor.pcap`

You can use the existing `telnet-raw.pcap` from the Gruppuppgift folder and modify it, or create a new one with the correct credentials.

### Team DELTA - DNS PCAP

```
# DNS queries should include:
# Normal DNS queries (cover traffic)
# Plus suspicious query:
Z2hvc3RfZmxhZw==.shadowtunnel.net

# Z2hvc3RfZmxhZw== decodes to "ghost_flag"
```

Create `team-delta/pcaps/dns-tunnel.pcap`

### Team ECHO - HTTP PCAP

```
# HTTP POST request:
POST /login HTTP/1.1
Host: portal.shadowsyndicate.net
Content-Type: application/x-www-form-urlencoded

username=kingpin&password=v0ss_m4st3rm1nd
```

Create `team-echo/pcaps/http-portal.pcap`

---

## PCAP Creation Tools

### Using tshark/editcap
```bash
# Capture live traffic
tshark -i lo -w output.pcap -f "port 25"

# Edit existing captures
editcap -c 100 input.pcap output.pcap
```

### Using scapy (Python)
```python
from scapy.all import *

# Example: Create simple TCP packet
pkt = IP(dst="192.168.1.1")/TCP(dport=25)/"EHLO test\r\n"
wrpcap("smtp.pcap", pkt)
```

### Using Existing Captures
Download from https://github.com/chrissanders/packets and modify:
- `mail_sender_client_1.pcapng` - for SMTP
- `http_dvwa_clearlogin.pcapng` - for HTTP
- `dns.pcap` - for DNS

---

## Running the Exercise

### Phase 1: Setup (Instructor)
1. Build Docker containers
2. Create/prepare PCAP files with credentials
3. Print briefing documents for each team
4. Prepare final debrief room

### Phase 2: Team Work (Students)
1. Distribute team briefings (e-zine style documents)
2. Give each team their PCAP file(s)
3. Teams analyze PCAPs independently
4. Teams access Docker challenges
5. Teams capture their flags

### Phase 3: Collaboration (All Students)
1. Teams meet in debrief room
2. Share password fragments
3. Share syndicate member identities
4. Combine to form master password
5. Complete final challenge worksheet

---

## Troubleshooting

### Docker Issues
```bash
# View logs
docker-compose logs team-alpha

# Restart specific service
docker-compose restart alpha-mail

# Rebuild
docker-compose up -d --build --force-recreate
```

### Port Conflicts
If ports are in use, modify `docker-compose.yml`:
```yaml
ports:
  - "2525:2525"   # Change the left (host) port
```

### Team BRAVO - Hidden File
The flag file is at `/.hidden/intel.txt` on the FTP server.

### Team CHARLIE - Command Sequence
The Telnet challenge requires commands in order:
1. `whoami`
2. `id`
3. `uname -a`
4. `cat /etc/shadow-ops/.classified`

If students skip steps, they get "Permission denied" with a hint.

### Team DELTA - DNS Record
Students must query the specific TXT record:
```bash
dig @localhost -p 5354 TXT ghost_flag.shadowtunnel.net
```

The subdomain `ghost_flag` is encoded as base64 in the PCAP: `Z2hvc3RfZmxhZw==`

---

## Customization

### Changing Credentials
Edit the Python files in each team's server directory:
- `team-alpha/smtp-server/mail_server.py`
- `team-bravo/ftp-server/ftp_server.py`
- `team-charlie/telnet-server/telnet_server.py`
- `team-delta/dns-server/dns_server.py`
- `team-echo/web-server/app.py`

Then rebuild: `docker-compose up -d --build`

### Changing Flag Format
Search and replace `SHADOW{` with your preferred format.

### Adjusting Difficulty
- **Easier:** Add more hints to briefings, pre-configure Wireshark filters
- **Harder:** Add encryption, require multiple steps, add decoy services

---

## Files Checklist

```
shadow-syndicate-ctf/
├── docker-compose.yml          ✓
├── INSTRUCTOR_README.md        ✓ (this file)
├── briefings/
│   ├── team-alpha-briefing.txt ✓
│   ├── team-bravo-briefing.txt ✓
│   ├── team-charlie-briefing.txt ✓
│   ├── team-delta-briefing.txt ✓
│   └── team-echo-briefing.txt  ✓
├── shared/
│   └── final-challenge/
│       └── FINAL_DEBRIEF.txt   ✓
├── team-alpha/
│   ├── Dockerfile              ✓
│   ├── smtp-server/            ✓
│   └── pcaps/                  [ ] Create SMTP PCAP
├── team-bravo/
│   ├── Dockerfile              ✓
│   ├── ftp-server/             ✓
│   └── pcaps/                  [ ] Create FTP PCAP
├── team-charlie/
│   ├── Dockerfile              ✓
│   ├── telnet-server/          ✓
│   └── pcaps/                  [ ] Create Telnet PCAP
├── team-delta/
│   ├── Dockerfile              ✓
│   ├── dns-server/             ✓
│   └── pcaps/                  [ ] Create DNS PCAP
└── team-echo/
    ├── Dockerfile              ✓
    ├── web-server/             ✓
    └── pcaps/                  [ ] Create HTTP PCAP
```

---

## Support

If students get stuck:
1. Check if Docker containers are running
2. Verify credentials match PCAP content
3. Review Wireshark filters in briefings
4. Remind them about the command sequence (Team CHARLIE)
5. Remind them to decode base64 (Teams ALPHA, DELTA)

---

## Preparing Student Materials

After generating PCAPs, prepare distribution packages:

```bash
# Copy briefings and PCAPs to student packages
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

Then give each team ONLY their folder from `student-packages/`.

---

Good luck with the exercise!

*"The truth is in the packets."*
