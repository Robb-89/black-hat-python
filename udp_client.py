#!/usr/bin/env python3
"""UDP client — send a datagram and show the reply.
Black Hat Python, chapter 2, extended into a small CLI tool.

Usage:
    python udp_client.py 127.0.0.1 9999
    python udp_client.py 127.0.0.1 9999 -m "ping"
    python udp_client.py 127.0.0.1 9999 -t 3
    python udp_client.py -h

Test locally with a listener in another terminal:
    nc -u -l 9999
"""

import argparse
import socket


def udp_client(host, port, data=b"", timeout=5):
    """Send a UDP datagram, return (reply_bytes, sender_addr).
    Raises socket.timeout if no reply arrives within `timeout` seconds."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.settimeout(timeout)
        client.sendto(data, (host, port))
        reply, addr = client.recvfrom(4096)
        return reply, addr


def print_response(host, port, reply, addr):
    """Print the sender, byte count, and decoded payload."""
    print("=" * 50)
    print(f" UDP reply for {host}:{port}")
    print("=" * 50)
    print(f" From   : {addr[0]}:{addr[1]}")
    print(f" Bytes  : {len(reply):,}")
    print(f" Data   : {reply.decode(errors='replace')}")
    print("=" * 50)


def main():
    parser = argparse.ArgumentParser(
        description="Minimal UDP client — send a datagram and show the reply."
    )
    parser.add_argument("host", help="target host/IP, e.g. 127.0.0.1")
    parser.add_argument("port", type=int, help="target UDP port")
    parser.add_argument("-m", "--message", default="Hello, UDP Server!",
                        help="message to send (default: 'Hello, UDP Server!')")
    parser.add_argument("-t", "--timeout", type=int, default=5,
                        help="seconds to wait for a reply (default: 5)")
    args = parser.parse_args()

    print(f"[*] Sending to {args.host}:{args.port}")
    try:
        reply, addr = udp_client(args.host, args.port,
                                 args.message.encode(), timeout=args.timeout)
        print_response(args.host, args.port, reply, addr)
    except socket.timeout:
        print("[-] No reply (packet lost, port filtered, or nothing listening)")
    except OSError as err:
        print(f"[-] Send/receive failed: {err}")


if __name__ == "__main__":
    main()