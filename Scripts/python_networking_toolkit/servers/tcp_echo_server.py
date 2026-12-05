#!/usr/bin/env python3
"""A simple multi-client TCP echo server for local networking practice."""
import argparse
import socket
import threading

def handle_client(connection, address):
    print(f"Client connected: {address}")
    with connection:
        while True:
            data = connection.recv(1024)
            if not data:
                break
            print(f"{address}: {data!r}")
            connection.sendall(data)
    print(f"Client disconnected: {address}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1",
                        help="Default is localhost; use 0.0.0.0 only when you intend LAN access.")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("Port must be between 1 and 65535.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((args.host, args.port))
        server.listen()
        print(f"Echo server listening on {args.host}:{args.port}. Press Ctrl+C to stop.")
        try:
            while True:
                connection, address = server.accept()
                threading.Thread(target=handle_client,
                                 args=(connection, address), daemon=True).start()
        except KeyboardInterrupt:
            print("\nServer shutting down.")

if __name__ == "__main__":
    main()
