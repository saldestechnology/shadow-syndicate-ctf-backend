#!/usr/bin/env python3
"""
Shadow Syndicate CTF - PCAP Generator
Creates custom packet captures for each team with the embedded credentials

Requirements: pip install scapy
"""

from scapy.all import *
import base64
import os

# Output directory
OUTPUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def generate_smtp_pcap():
    """Generate SMTP capture for Team ALPHA"""
    print("[*] Generating SMTP capture for Team ALPHA...")

    username = "v.petrov"
    password = "c00rd1nat0r_2025"
    username_b64 = base64.b64encode(username.encode()).decode()
    password_b64 = base64.b64encode(password.encode()).decode()

    # Simulated SMTP conversation
    client_ip = "10.0.0.100"
    server_ip = "10.0.0.50"

    packets = []

    # TCP handshake
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54321, dport=25, flags="S", seq=1000))
    packets.append(IP(src=server_ip, dst=client_ip)/TCP(sport=25, dport=54321, flags="SA", seq=2000, ack=1001))
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54321, dport=25, flags="A", seq=1001, ack=2001))

    # SMTP conversation
    smtp_exchange = [
        (server_ip, client_ip, "220 mail.shadowsyndicate.net SMTP Ready\r\n"),
        (client_ip, server_ip, "EHLO client.local\r\n"),
        (server_ip, client_ip, "250-mail.shadowsyndicate.net\r\n250-AUTH LOGIN PLAIN\r\n250 OK\r\n"),
        (client_ip, server_ip, "AUTH LOGIN\r\n"),
        (server_ip, client_ip, "334 VXNlcm5hbWU6\r\n"),  # "Username:" in base64
        (client_ip, server_ip, f"{username_b64}\r\n"),
        (server_ip, client_ip, "334 UGFzc3dvcmQ6\r\n"),  # "Password:" in base64
        (client_ip, server_ip, f"{password_b64}\r\n"),
        (server_ip, client_ip, "235 Authentication successful\r\n"),
        (client_ip, server_ip, "MAIL FROM:<coordinator@shadowsyndicate.net>\r\n"),
        (server_ip, client_ip, "250 OK\r\n"),
        (client_ip, server_ip, "RCPT TO:<smuggler@shadowsyndicate.net>\r\n"),
        (server_ip, client_ip, "250 OK\r\n"),
        (client_ip, server_ip, "DATA\r\n"),
        (server_ip, client_ip, "354 Start mail input\r\n"),
        (client_ip, server_ip, "Subject: Package Ready\r\n\r\nNina, the package is ready.\r\nCoordinates sent via secure channel.\r\n-V\r\n.\r\n"),
        (server_ip, client_ip, "250 OK\r\n"),
        (client_ip, server_ip, "QUIT\r\n"),
        (server_ip, client_ip, "221 Bye\r\n"),
    ]

    seq_client = 1001
    seq_server = 2001

    for src, dst, data in smtp_exchange:
        if src == client_ip:
            pkt = IP(src=src, dst=dst)/TCP(sport=54321, dport=25, flags="PA", seq=seq_client, ack=seq_server)/Raw(data.encode())
            seq_client += len(data)
        else:
            pkt = IP(src=src, dst=dst)/TCP(sport=25, dport=54321, flags="PA", seq=seq_server, ack=seq_client)/Raw(data.encode())
            seq_server += len(data)
        packets.append(pkt)

    output_path = os.path.join(OUTPUT_DIR, "team-alpha", "pcaps", "smtp-capture.pcap")
    wrpcap(output_path, packets)
    print(f"    Created: {output_path}")
    print(f"    Credentials: {username} / {password}")
    print(f"    Base64: {username_b64} / {password_b64}")


def generate_ftp_pcap():
    """Generate FTP capture for Team BRAVO"""
    print("[*] Generating FTP capture for Team BRAVO...")

    username = "n.chen"
    password = "smuggl3r_ftw!"

    client_ip = "10.0.0.100"
    server_ip = "10.0.0.60"

    packets = []

    # TCP handshake
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54322, dport=21, flags="S", seq=1000))
    packets.append(IP(src=server_ip, dst=client_ip)/TCP(sport=21, dport=54322, flags="SA", seq=2000, ack=1001))
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54322, dport=21, flags="A", seq=1001, ack=2001))

    # FTP conversation
    ftp_exchange = [
        (server_ip, client_ip, "220 Shadow Syndicate FTP - Dead Drop Server\r\n"),
        (client_ip, server_ip, f"USER {username}\r\n"),
        (server_ip, client_ip, "331 User name okay, need password\r\n"),
        (client_ip, server_ip, f"PASS {password}\r\n"),
        (server_ip, client_ip, "230 User logged in, proceed\r\n"),
        (client_ip, server_ip, "PWD\r\n"),
        (server_ip, client_ip, "257 \"/\" is current directory\r\n"),
        (client_ip, server_ip, "CWD .hidden\r\n"),
        (server_ip, client_ip, "250 Directory changed to /.hidden\r\n"),
        (client_ip, server_ip, "LIST\r\n"),
        (server_ip, client_ip, "150 Opening data connection\r\n"),
        (server_ip, client_ip, "226 Transfer complete\r\n"),
        (client_ip, server_ip, "RETR intel.txt\r\n"),
        (server_ip, client_ip, "150 Opening data connection\r\n"),
        (server_ip, client_ip, "226 Transfer complete\r\n"),
        (client_ip, server_ip, "QUIT\r\n"),
        (server_ip, client_ip, "221 Goodbye\r\n"),
    ]

    seq_client = 1001
    seq_server = 2001

    for src, dst, data in ftp_exchange:
        if src == client_ip:
            pkt = IP(src=src, dst=dst)/TCP(sport=54322, dport=21, flags="PA", seq=seq_client, ack=seq_server)/Raw(data.encode())
            seq_client += len(data)
        else:
            pkt = IP(src=src, dst=dst)/TCP(sport=21, dport=54322, flags="PA", seq=seq_server, ack=seq_client)/Raw(data.encode())
            seq_server += len(data)
        packets.append(pkt)

    output_path = os.path.join(OUTPUT_DIR, "team-bravo", "pcaps", "ftp-exfil.pcap")
    wrpcap(output_path, packets)
    print(f"    Created: {output_path}")
    print(f"    Credentials: {username} / {password}")


def generate_telnet_pcap():
    """Generate Telnet capture for Team CHARLIE"""
    print("[*] Generating Telnet capture for Team CHARLIE...")

    username = "mwebb"
    password = "br34ch3r_b4ckd00r"

    client_ip = "10.0.0.100"
    server_ip = "10.0.0.15"

    packets = []

    # TCP handshake
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54323, dport=23, flags="S", seq=1000))
    packets.append(IP(src=server_ip, dst=client_ip)/TCP(sport=23, dport=54323, flags="SA", seq=2000, ack=1001))
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54323, dport=23, flags="A", seq=1001, ack=2001))

    # Telnet conversation (character by character simulation, but we'll batch for simplicity)
    telnet_exchange = [
        (server_ip, client_ip, "NexGen Industries Development Server\r\nnexgen-dev01 login: "),
        (client_ip, server_ip, f"{username}\r\n"),
        (server_ip, client_ip, "Password: "),
        (client_ip, server_ip, f"{password}\r\n"),
        (server_ip, client_ip, "Last login: Mon Jan 13 09:15:22 2025 from 10.0.0.100\r\nmwebb@nexgen-dev01:~$ "),
        (client_ip, server_ip, "whoami\r\n"),
        (server_ip, client_ip, "mwebb\r\nmwebb@nexgen-dev01:~$ "),
        (client_ip, server_ip, "id\r\n"),
        (server_ip, client_ip, "uid=1001(mwebb) gid=1001(mwebb) groups=1001(mwebb),27(sudo),1002(shadow-ops)\r\nmwebb@nexgen-dev01:~$ "),
        (client_ip, server_ip, "uname -a\r\n"),
        (server_ip, client_ip, "Linux nexgen-dev01 5.4.0-42-generic #46-Ubuntu SMP x86_64 GNU/Linux\r\nmwebb@nexgen-dev01:~$ "),
        (client_ip, server_ip, "cat /etc/shadow-ops/.classified\r\n"),
        (server_ip, client_ip, "[CLASSIFIED CONTENT - ACCESS GRANTED]\r\nmwebb@nexgen-dev01:~$ "),
        (client_ip, server_ip, "exit\r\n"),
        (server_ip, client_ip, "logout\r\n"),
    ]

    seq_client = 1001
    seq_server = 2001

    for src, dst, data in telnet_exchange:
        if src == client_ip:
            pkt = IP(src=src, dst=dst)/TCP(sport=54323, dport=23, flags="PA", seq=seq_client, ack=seq_server)/Raw(data.encode())
            seq_client += len(data)
        else:
            pkt = IP(src=src, dst=dst)/TCP(sport=23, dport=54323, flags="PA", seq=seq_server, ack=seq_client)/Raw(data.encode())
            seq_server += len(data)
        packets.append(pkt)

    output_path = os.path.join(OUTPUT_DIR, "team-charlie", "pcaps", "telnet-backdoor.pcap")
    wrpcap(output_path, packets)
    print(f"    Created: {output_path}")
    print(f"    Credentials: {username} / {password}")
    print(f"    Command sequence: whoami -> id -> uname -a -> cat /etc/shadow-ops/.classified")


def generate_dns_pcap():
    """Generate DNS capture for Team DELTA"""
    print("[*] Generating DNS capture for Team DELTA...")

    # The secret record name, base64 encoded (keep padding for proper decoding)
    secret_record = "ghost_flag"
    secret_b64 = base64.b64encode(secret_record.encode()).decode()

    client_ip = "10.0.0.100"
    dns_server = "10.0.0.53"

    packets = []

    # Normal DNS queries (cover traffic)
    normal_queries = [
        "www.google.com",
        "mail.company.org",
        "api.service.io",
        "www.shadowtunnel.net",
        "mail.shadowtunnel.net",
    ]

    for domain in normal_queries:
        # Query
        dns_query = IP(dst=dns_server, src=client_ip)/UDP(sport=RandShort(), dport=53)/DNS(rd=1, qd=DNSQR(qname=domain))
        packets.append(dns_query)
        # Response
        dns_response = IP(dst=client_ip, src=dns_server)/UDP(sport=53, dport=dns_query[UDP].sport)/DNS(id=dns_query[DNS].id, qr=1, aa=1, qd=dns_query[DNS].qd, an=DNSRR(rrname=domain, rdata="192.168.1.100"))
        packets.append(dns_response)

    # Suspicious encoded query (the clue!)
    encoded_query = f"{secret_b64}.shadowtunnel.net"
    dns_query = IP(dst=dns_server, src=client_ip)/UDP(sport=RandShort(), dport=53)/DNS(rd=1, qd=DNSQR(qname=encoded_query, qtype="TXT"))
    packets.append(dns_query)

    # More cover traffic
    for domain in ["ftp.shadowtunnel.net", "ns1.shadowtunnel.net"]:
        dns_query = IP(dst=dns_server, src=client_ip)/UDP(sport=RandShort(), dport=53)/DNS(rd=1, qd=DNSQR(qname=domain))
        packets.append(dns_query)

    output_path = os.path.join(OUTPUT_DIR, "team-delta", "pcaps", "dns-tunnel.pcap")
    wrpcap(output_path, packets)
    print(f"    Created: {output_path}")
    print(f"    Secret record: {secret_record}.shadowtunnel.net")
    print(f"    Encoded as: {secret_b64}.shadowtunnel.net")
    print(f"    Students should decode '{secret_b64}' to get '{secret_record}'")


def generate_http_pcap():
    """Generate HTTP capture for Team ECHO"""
    print("[*] Generating HTTP capture for Team ECHO...")

    username = "kingpin"
    password = "v0ss_m4st3rm1nd"

    client_ip = "10.0.0.100"
    server_ip = "10.0.0.80"

    packets = []

    # TCP handshake
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54324, dport=80, flags="S", seq=1000))
    packets.append(IP(src=server_ip, dst=client_ip)/TCP(sport=80, dport=54324, flags="SA", seq=2000, ack=1001))
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54324, dport=80, flags="A", seq=1001, ack=2001))

    # HTTP GET login page
    get_request = f"GET /login HTTP/1.1\r\nHost: portal.shadowsyndicate.net\r\nUser-Agent: Mozilla/5.0\r\n\r\n"
    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54324, dport=80, flags="PA", seq=1001, ack=2001)/Raw(get_request.encode()))

    get_response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n<html><body><form action='/login' method='POST'>Login</form></body></html>"
    packets.append(IP(src=server_ip, dst=client_ip)/TCP(sport=80, dport=54324, flags="PA", seq=2001, ack=1001+len(get_request))/Raw(get_response.encode()))

    # HTTP POST login (THE CREDENTIALS!)
    post_body = f"username={username}&password={password}"
    post_request = f"POST /login HTTP/1.1\r\nHost: portal.shadowsyndicate.net\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: {len(post_body)}\r\n\r\n{post_body}"

    packets.append(IP(src=client_ip, dst=server_ip)/TCP(sport=54324, dport=80, flags="PA", seq=1001+len(get_request), ack=2001+len(get_response))/Raw(post_request.encode()))

    post_response = "HTTP/1.1 302 Found\r\nLocation: /dashboard\r\nSet-Cookie: session=abc123\r\n\r\n"
    packets.append(IP(src=server_ip, dst=client_ip)/TCP(sport=80, dport=54324, flags="PA", seq=2001+len(get_response), ack=1001+len(get_request)+len(post_request))/Raw(post_response.encode()))

    output_path = os.path.join(OUTPUT_DIR, "team-echo", "pcaps", "http-portal.pcap")
    wrpcap(output_path, packets)
    print(f"    Created: {output_path}")
    print(f"    Credentials: {username} / {password}")
    print(f"    POST body: {post_body}")


def main():
    print("=" * 60)
    print("  Shadow Syndicate CTF - PCAP Generator")
    print("=" * 60)
    print()

    # Ensure pcap directories exist
    for team in ["team-alpha", "team-bravo", "team-charlie", "team-delta", "team-echo"]:
        pcap_dir = os.path.join(OUTPUT_DIR, team, "pcaps")
        os.makedirs(pcap_dir, exist_ok=True)

    generate_smtp_pcap()
    print()
    generate_ftp_pcap()
    print()
    generate_telnet_pcap()
    print()
    generate_dns_pcap()
    print()
    generate_http_pcap()

    print()
    print("=" * 60)
    print("  All PCAPs generated successfully!")
    print("=" * 60)
    print()
    print("  Next steps:")
    print("  1. Review the generated PCAPs in Wireshark")
    print("  2. Run: docker-compose up -d --build")
    print("  3. Test each challenge with the credentials")
    print("  4. Distribute briefings and PCAPs to teams")
    print()


if __name__ == "__main__":
    main()
