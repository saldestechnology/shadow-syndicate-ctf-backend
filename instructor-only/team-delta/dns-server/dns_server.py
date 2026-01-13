#!/usr/bin/env python3
"""
Shadow Syndicate CTF - Team DELTA Challenge
DNS Server with hidden TXT records for the covert channel challenge
"""

from dnslib import DNSRecord, DNSHeader, RR, QTYPE, A, TXT, CNAME
from dnslib.server import DNSServer, BaseResolver
import threading
import base64

# The domain we control
DOMAIN = "shadowtunnel.net"

# Hidden TXT record name - students must decode from PCAP
SECRET_RECORD = "ghost_flag"

# The flag content
FLAG_TXT = """
SHADOW SYNDICATE - CLASSIFIED INTEL
====================================
Codename: The Ghost
Real Name: Yuki Tanaka
Origin: Tokyo, Japan
Role: Covert communications and DNS infrastructure

PASSWORD FRAGMENT #4 OF 5:
SHADOW{3_CTF}

OPERATIONAL NOTES:
- Yuki Tanaka, age 31, former network security researcher
- Expert in DNS protocol manipulation and tunneling
- Designed all syndicate covert channels
- The Coordinator uses this for emergency comms

Remember: The truth is in the packets.
"""

# Decoy records
RECORDS = {
    # Normal-looking records
    "www": {"A": "192.168.1.10"},
    "mail": {"A": "192.168.1.20"},
    "ftp": {"A": "192.168.1.30"},
    "ns1": {"A": "192.168.1.1"},
    "ns2": {"A": "192.168.1.2"},

    # The secret flag record
    SECRET_RECORD: {"TXT": FLAG_TXT},

    # Red herrings
    "secret": {"TXT": "Nice try! But the real secret is encoded differently..."},
    "flag": {"TXT": "Not here! Think about what you saw in the PCAP."},
    "admin": {"TXT": "No flags here. Look for encoded subdomains."},
}


class ShadowDNSResolver(BaseResolver):
    def resolve(self, request, handler):
        reply = request.reply()
        qname = str(request.q.qname).rstrip('.')
        qtype = QTYPE[request.q.qtype]

        print(f"[DNS] Query: {qname} ({qtype})")

        # Check if it's for our domain
        if qname.endswith(DOMAIN) or qname == DOMAIN:
            # Extract subdomain
            if qname == DOMAIN:
                subdomain = "@"
            else:
                subdomain = qname[:-len(DOMAIN)-1]  # Remove .shadowtunnel.net

            print(f"[DNS] Subdomain: {subdomain}")

            # Check if we have this record
            if subdomain in RECORDS:
                record_data = RECORDS[subdomain]

                if qtype == "A" and "A" in record_data:
                    reply.add_answer(RR(
                        qname,
                        QTYPE.A,
                        rdata=A(record_data["A"]),
                        ttl=300
                    ))

                elif qtype == "TXT" and "TXT" in record_data:
                    # Split long TXT records into chunks
                    txt_data = record_data["TXT"]
                    reply.add_answer(RR(
                        qname,
                        QTYPE.TXT,
                        rdata=TXT(txt_data),
                        ttl=300
                    ))

            # Check for encoded subdomains (DNS tunneling simulation)
            elif self._looks_like_base64(subdomain):
                try:
                    decoded = base64.b64decode(subdomain + "==").decode('utf-8', errors='ignore')
                    print(f"[DNS] Decoded tunneled data: {decoded}")
                    # Respond with acknowledgment
                    reply.add_answer(RR(
                        qname,
                        QTYPE.TXT,
                        rdata=TXT(f"ACK: {decoded[:20]}..."),
                        ttl=60
                    ))
                except:
                    pass

        # If no answers, return NXDOMAIN
        if not reply.rr:
            reply.header.rcode = 3  # NXDOMAIN

        return reply

    def _looks_like_base64(self, s):
        """Check if string looks like base64 encoded data"""
        import re
        # Base64 pattern: alphanumeric plus +/= (but subdomains use - and _ instead)
        if len(s) > 10 and re.match(r'^[A-Za-z0-9_-]+$', s):
            # Check if mostly random-looking
            return True
        return False


def main():
    print("=" * 60)
    print("  Shadow Syndicate CTF - Team DELTA DNS Server")
    print("  The Ghost's Covert Channel")
    print("=" * 60)

    resolver = ShadowDNSResolver()

    # Start UDP server
    udp_server = DNSServer(resolver, port=5353, address="0.0.0.0")
    udp_server.start_thread()
    print("[DNS] UDP server started on port 5353")

    # Start TCP server
    tcp_server = DNSServer(resolver, port=5353, address="0.0.0.0", tcp=True)
    tcp_server.start_thread()
    print("[DNS] TCP server started on port 5353")

    # Keep running
    try:
        while True:
            threading.Event().wait(1)
    except KeyboardInterrupt:
        print("\n[DNS] Shutting down...")
        udp_server.stop()
        tcp_server.stop()


if __name__ == "__main__":
    main()
