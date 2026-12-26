#!/usr/bin/env python3
"""TCP/HTTP client — fetch a web response and display it readably.
Black Hat Python, chapter 2, extended into a small CLI tool.

Usage:
    python tcp_client.py example.com
    python tcp_client.py google.com 80
    python tcp_client.py www.google.com 80 -v pretty
    python tcp_client.py example.com -v text -t 10
    python tcp_client.py -h
"""

import argparse
import socket

from bs4 import BeautifulSoup


def tcp_client(host, port, data=b"", timeout=5):
    """Open a TCP connection, send `data`, return the full response as bytes."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(timeout)
        client.connect((host, port))

        if data:
            client.sendall(data)

        response = b""
        while True:
            chunk = client.recv(4096)
            if not chunk:
                break
            response += chunk
        return response


def print_response(host, port, raw):
    """Print the status line, key headers, and body size."""
    head, _, body = raw.partition(b"\r\n\r\n")
    lines = head.decode(errors="replace").split("\r\n")

    status = lines[0] if lines else "(no status line)"
    headers = {}
    for line in lines[1:]:
        if ": " in line:
            k, v = line.split(": ", 1)
            headers[k] = v

    print("=" * 50)
    print(f" Response from {host}:{port}")
    print("=" * 50)
    print(f" Status       : {status}")
    print(f" Server       : {headers.get('Server', '(not sent)')}")
    print(f" Content-Type : {headers.get('Content-Type', '(not sent)')}")
    if "Location" in headers:
        print(f" Location     : {headers['Location']}")
    print(f" Body size    : {len(body):,} bytes")
    print("=" * 50)


def show_body(raw, mode="pretty"):
    """Display the HTML body nicely.
       mode="pretty" -> indented HTML structure
       mode="text"   -> just the visible text, tags stripped
    """
    _, _, body = raw.partition(b"\r\n\r\n")
    soup = BeautifulSoup(body, "html.parser")

    if mode == "text":
        print(soup.get_text(separator="\n", strip=True))
    else:
        print(soup.prettify())


def main():
    parser = argparse.ArgumentParser(
        description="Minimal TCP/HTTP client — fetch and display a web response."
    )
    parser.add_argument("host", help="target host, e.g. example.com (no http://)")
    parser.add_argument("port", type=int, nargs="?", default=80,
                        help="target port (default: 80)")
    parser.add_argument("-v", "--view", choices=["summary", "pretty", "text"],
                        default="summary",
                        help="how to show the body (default: summary)")
    parser.add_argument("-t", "--timeout", type=int, default=5,
                        help="connection timeout in seconds (default: 5)")
    args = parser.parse_args()

    request = (
        f"GET / HTTP/1.1\r\n"
        f"Host: {args.host}\r\n"
        f"Connection: close\r\n\r\n"
    ).encode()

    print(f"[*] Connecting to {args.host}:{args.port}")
    try:
        reply = tcp_client(args.host, args.port, request, timeout=args.timeout)
        print_response(args.host, args.port, reply)
        if args.view in ("pretty", "text"):
            print("\n── Body ──")
            show_body(reply, args.view)
    except (socket.timeout, OSError) as err:
        print(f"[-] Connection failed: {err}")


if __name__ == "__main__":
    main()