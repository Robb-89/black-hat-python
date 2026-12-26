# Black Hat Python

A collection of offensive-security and networking tools written in Python while
working through *Black Hat Python* (2nd ed.) and building out my own extensions.
Each script is a small, self-contained command-line tool.

## Tools

| Script | Description |
| --- | --- |
| `recon.py` | Web reconnaissance scanner. Resolves DNS, fingerprints server headers, extracts internal/external links, enumerates forms, pulls HTML comments, discovers JavaScript files, and greps them for interesting strings (API keys, tokens, secrets, internal URLs). Saves results to `recon.txt`. |
| `password_cracker.py` | SHA-256 dictionary attack. Takes a target hash, hashes each word in a wordlist, and reports a match if the password is found. |
| `hasher.py` | SHA-256 hashing utility. Takes a string and prints its hex digest — useful for generating target hashes to test the cracker. |
| `password_store.py` | Secure password hashing with bcrypt (salt + cost factor). Demonstrates how real systems store passwords, and why a plain SHA-256 hash is crackable while a salted bcrypt hash is not. |
| `log_scanner.py` | Command-line log search. Greps one or more log files for regular-expression patterns (defaults to ERROR / WARN / CRITICAL), with case-insensitive and custom-pattern options. |
| `tcp_client.py` | TCP/HTTP client. Connects to a host, sends a GET request, and displays the status line, headers, and body (summary, prettified HTML, or text-only views). |
| `tcp_server.py` | Multithreaded TCP server. Accepts connections, spawns a thread per client, and returns an ACK. |
| `udp_client.py` | UDP client. Sends a datagram to a host and displays the reply. |
| `passwords.txt` | Small common-password wordlist used for testing the crackers. |

## Usage

Most tools are run directly with Python 3. Examples:

```bash
# Hash a string, then crack it
python3 hasher.py
python3 password_cracker.py

# Store a password securely with bcrypt
python3 password_store.py

# Recon a target (edit the targets list in the file first)
python3 recon.py

# Search logs for errors
python3 log_scanner.py /var/log/system.log -i

# Fetch a web response over a raw TCP socket
python3 tcp_client.py example.com 80 -v pretty

# Send a UDP datagram
python3 udp_client.py 127.0.0.1 9999 -m "ping"
```

Several tools support `-h` for full options.

## Requirements

- Python 3.12+
- Third-party libraries:

```bash
pip install bcrypt requests beautifulsoup4 lxml
```

`bcrypt` is used by `password_store.py`; `requests` and `beautifulsoup4` by
`recon.py` and `tcp_client.py`.

## Setup (optional, virtual environment)

```bash
cd black-hat-python
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install bcrypt requests beautifulsoup4 lxml
```

Python 3.12 is recommended — newer releases sometimes lack prebuilt wheels for
libraries like lxml, which forces slow source builds.

## Disclaimer

These tools are for education and for authorized security testing only. Use them
only against systems you own or have explicit written permission to test.
Unauthorized scanning, access, or password cracking is illegal.