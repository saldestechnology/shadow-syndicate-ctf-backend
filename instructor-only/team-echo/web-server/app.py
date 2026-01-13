#!/usr/bin/env python3
"""
Shadow Syndicate CTF - Team ECHO Challenge
Web portal for The Kingpin's command center
"""

from flask import Flask, render_template_string, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = 'shadow_syndicate_ctf_2025'

# Valid credentials (found in PCAP)
VALID_USER = "kingpin"
VALID_PASS = "v0ss_m4st3rm1nd"

# HTML Templates
LOGIN_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Corporate Portal</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
            color: #fff;
        }
        .login-box {
            background: rgba(255,255,255,0.1);
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 0 20px rgba(0,0,0,0.3);
            width: 300px;
        }
        h2 { text-align: center; margin-bottom: 30px; }
        input {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            border: none;
            border-radius: 5px;
            box-sizing: border-box;
        }
        input[type="text"], input[type="password"] {
            background: rgba(255,255,255,0.2);
            color: #fff;
        }
        input[type="submit"] {
            background: #4a90d9;
            color: #fff;
            cursor: pointer;
            font-weight: bold;
        }
        input[type="submit"]:hover { background: #357abd; }
        .error { color: #ff6b6b; text-align: center; margin: 10px 0; }
        .subtle { color: #666; font-size: 11px; text-align: center; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>🏢 Corporate Portal</h2>
        {% if error %}
        <p class="error">{{ error }}</p>
        {% endif %}
        <form method="POST" action="/login">
            <input type="text" name="username" placeholder="Username" required>
            <input type="password" name="password" placeholder="Password" required>
            <input type="submit" value="Login">
        </form>
        <p class="subtle">Authorized personnel only</p>
    </div>
</body>
</html>
"""

DASHBOARD_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Shadow Syndicate - Command Center</title>
    <style>
        body {
            font-family: 'Courier New', monospace;
            background: #0a0a0a;
            color: #00ff00;
            margin: 0;
            padding: 20px;
        }
        .header {
            border: 1px solid #00ff00;
            padding: 20px;
            margin-bottom: 20px;
            text-align: center;
        }
        .nav {
            margin: 20px 0;
            padding: 10px;
            border-bottom: 1px solid #00ff00;
        }
        .nav a {
            color: #00ff00;
            margin-right: 20px;
            text-decoration: none;
        }
        .nav a:hover { text-decoration: underline; }
        .content { padding: 20px; }
        .classified { color: #ff0000; }
        pre {
            background: #111;
            padding: 15px;
            border: 1px solid #333;
            overflow-x: auto;
        }
    </style>
</head>
<body>
    <div class="header">
        <pre>
███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗
██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║
███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║
╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║
███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝
╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝

███████╗██╗   ██╗███╗   ██╗██████╗ ██╗ ██████╗ █████╗ ████████╗███████╗
██╔════╝╚██╗ ██╔╝████╗  ██║██╔══██╗██║██╔════╝██╔══██╗╚══██╔══╝██╔════╝
███████╗ ╚████╔╝ ██╔██╗ ██║██║  ██║██║██║     ███████║   ██║   █████╗
╚════██║  ╚██╔╝  ██║╚██╗██║██║  ██║██║██║     ██╔══██║   ██║   ██╔══╝
███████║   ██║   ██║ ╚████║██████╔╝██║╚██████╗██║  ██║   ██║   ███████╗
╚══════╝   ╚═╝   ╚═╝  ╚═══╝╚═════╝ ╚═╝ ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝
        </pre>
        <h2>[ COMMAND CENTER ]</h2>
    </div>

    <div class="nav">
        [ <a href="/dashboard">Dashboard</a> ]
        [ <a href="/members">Members</a> ]
        [ <a href="/operations">Operations</a> ]
        [ <a href="/classified" class="classified">CLASSIFIED</a> ]
        [ <a href="/logout">Logout</a> ]
    </div>

    <div class="content">
        <h3>&gt; Welcome, {{ username }}</h3>
        <p>System Status: <span style="color:#00ff00">OPERATIONAL</span></p>
        <p>Active Operations: 3</p>
        <p>Last Login: 2025-01-12 23:45:17 UTC</p>

        <pre>
+--------------------------------------------------+
|             SYNDICATE STATUS BOARD               |
+--------------------------------------------------+
| The Coordinator (Viktor) .... ACTIVE             |
| The Smuggler (Nina) ......... ACTIVE             |
| The Breacher (Marcus) ....... ACTIVE             |
| The Ghost (Yuki) ............ ACTIVE             |
| The Kingpin ................. COMMANDING         |
+--------------------------------------------------+
| Current Target: NexGen Industries                |
| Status: EXFILTRATION COMPLETE                    |
| Next Phase: AWAIT BUYER CONFIRMATION             |
+--------------------------------------------------+
        </pre>
    </div>
</body>
</html>
"""

CLASSIFIED_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Shadow Syndicate - CLASSIFIED</title>
    <style>
        body {
            font-family: 'Courier New', monospace;
            background: #0a0a0a;
            color: #ff0000;
            margin: 0;
            padding: 20px;
        }
        .header { border: 1px solid #ff0000; padding: 20px; margin-bottom: 20px; }
        .nav {
            margin: 20px 0;
            padding: 10px;
            border-bottom: 1px solid #ff0000;
        }
        .nav a { color: #ff0000; margin-right: 20px; text-decoration: none; }
        pre {
            background: #111;
            padding: 20px;
            border: 2px solid #ff0000;
            color: #00ff00;
        }
        .intel-box {
            border: 2px solid #ff0000;
            padding: 20px;
            margin: 20px 0;
            background: #110000;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>⚠️ CLASSIFIED INTELLIGENCE ⚠️</h1>
        <p>EYES ONLY - KINGPIN CLEARANCE REQUIRED</p>
    </div>

    <div class="nav">
        [ <a href="/dashboard">Dashboard</a> ]
        [ <a href="/members">Members</a> ]
        [ <a href="/operations">Operations</a> ]
        [ <a href="/classified">CLASSIFIED</a> ]
        [ <a href="/logout">Logout</a> ]
    </div>

    <div class="intel-box">
<pre>
═══════════════════════════════════════════════════════════════
              SHADOW SYNDICATE - CLASSIFIED INTEL
═══════════════════════════════════════════════════════════════

AGENT IDENTIFICATION CONFIRMED
------------------------------
Codename:    The Kingpin
Real Name:   Alexander Voss
Origin:      Zurich, Switzerland
Role:        Syndicate founder and commander
Status:      COMMANDING

PASSWORD FRAGMENT #5 OF 5 (FINAL PIECE):
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                    SHADOW{_2025}                            │
│                                                             │
│         This is fragment 5 of 5. You have found            │
│         the final piece! Combine all fragments             │
│         in order to unlock the master key.                 │
│                                                             │
│         FULL KEY: SH4D0 + W_SYN + D1C4T + 3_CTF + _2025    │
│                                                             │
└─────────────────────────────────────────────────────────────┘

OPERATIONAL NOTES:
- Alexander Voss, age 48, former investment banker
- Founded Shadow Syndicate in 2018
- Net worth estimated at $200+ million (illicit gains)
- Commands all syndicate operations via this portal

SYNDICATE HIERARCHY:
┌─────────────────────────────────────────────────────────────┐
│                    THE KINGPIN                              │
│                  Alexander Voss                             │
│                        │                                    │
│         ┌──────────────┼──────────────┐                     │
│         │              │              │                     │
│   COORDINATOR     SMUGGLER      BREACHER                    │
│   Viktor Petrov   Nina Chen    Marcus Webb                  │
│         │                                                   │
│         └──────────── GHOST ────────────┘                   │
│                   Yuki Tanaka                               │
│              (Covert Communications)                        │
└─────────────────────────────────────────────────────────────┘

NexGen Operation Summary:
- Total value exfiltrated: $47,000,000
- Buyer: [REDACTED - Eastern European Conglomerate]
- Payment method: Cryptocurrency
- Status: Awaiting final transfer

Remember: The truth is in the packets.

═══════════════════════════════════════════════════════════════
</pre>
    </div>
</body>
</html>
"""

MEMBERS_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Shadow Syndicate - Members</title>
    <style>
        body { font-family: 'Courier New', monospace; background: #0a0a0a; color: #00ff00; padding: 20px; }
        .nav { margin: 20px 0; padding: 10px; border-bottom: 1px solid #00ff00; }
        .nav a { color: #00ff00; margin-right: 20px; text-decoration: none; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #00ff00; padding: 10px; text-align: left; }
        th { background: #003300; }
    </style>
</head>
<body>
    <h1>[ SYNDICATE MEMBERS ]</h1>
    <div class="nav">
        [ <a href="/dashboard">Dashboard</a> ]
        [ <a href="/members">Members</a> ]
        [ <a href="/operations">Operations</a> ]
        [ <a href="/classified" style="color:#ff0000">CLASSIFIED</a> ]
        [ <a href="/logout">Logout</a> ]
    </div>

    <table>
        <tr><th>Codename</th><th>Role</th><th>Status</th><th>Last Active</th></tr>
        <tr><td>The Coordinator</td><td>Communications</td><td style="color:#0f0">ACTIVE</td><td>2025-01-13 08:30</td></tr>
        <tr><td>The Smuggler</td><td>Data Transfer</td><td style="color:#0f0">ACTIVE</td><td>2025-01-12 22:15</td></tr>
        <tr><td>The Breacher</td><td>Initial Access</td><td style="color:#0f0">ACTIVE</td><td>2025-01-13 03:45</td></tr>
        <tr><td>The Ghost</td><td>Covert Comms</td><td style="color:#0f0">ACTIVE</td><td>2025-01-12 19:00</td></tr>
        <tr><td>The Kingpin</td><td>Command</td><td style="color:#ff0">COMMANDING</td><td>NOW</td></tr>
    </table>
</body>
</html>
"""


@app.route('/')
def index():
    if 'logged_in' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if username == VALID_USER and password == VALID_PASS:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid credentials'

    return render_template_string(LOGIN_PAGE, error=error)


@app.route('/dashboard')
def dashboard():
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    return render_template_string(DASHBOARD_PAGE, username=session.get('username', 'Agent'))


@app.route('/classified')
def classified():
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    return render_template_string(CLASSIFIED_PAGE)


@app.route('/members')
def members():
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    return render_template_string(MEMBERS_PAGE)


@app.route('/operations')
def operations():
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    return """
    <html><head><title>Operations</title>
    <style>body{font-family:monospace;background:#0a0a0a;color:#00ff00;padding:20px;}</style>
    </head><body>
    <h1>[ OPERATIONS LOG ]</h1>
    <p><a href="/dashboard" style="color:#0f0">Back to Dashboard</a></p>
    <pre>
2025-01-05 - Operation NexGen initiated
2025-01-06 - Initial access obtained (Breacher)
2025-01-07 - Reconnaissance complete
2025-01-08 - Data location identified
2025-01-09 - Exfiltration begun (Smuggler)
2025-01-10 - Exfiltration complete
2025-01-11 - Tracks covered
2025-01-12 - Buyer contacted
2025-01-13 - Awaiting payment confirmation
    </pre>
    </body></html>
    """


@app.route('/admin')
def admin():
    """Hidden admin panel - bonus discovery"""
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    return """
    <html><head><title>Admin Panel</title>
    <style>body{font-family:monospace;background:#0a0a0a;color:#ff0;padding:20px;}</style>
    </head><body>
    <h1>⚠️ ADMIN PANEL ⚠️</h1>
    <p>You found the hidden admin panel! Good work, investigator.</p>
    <p>But the main flag is in /classified</p>
    <p><a href="/dashboard" style="color:#ff0">Back to Dashboard</a></p>
    </body></html>
    """


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    print("=" * 60)
    print("  Shadow Syndicate CTF - Team ECHO Web Server")
    print("  The Kingpin's Command Center")
    print("=" * 60)

    app.run(host='0.0.0.0', port=8080, debug=False)
