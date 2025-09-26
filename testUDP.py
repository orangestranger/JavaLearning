# -*- coding: utf-8 -*-
from __future__ import print_function
import socket
import sys
import logging


if sys.version_info[0] == 2:
    input = raw_input

def usage():
    print("Usage:")
    print("  Server: python udp-test.py <local-port>")
    print("  Client: python udp-test.py <host:port>")
    sys.exit(1)

def parse_addr(s):
    if ":" in s:
        host, port = s.rsplit(":", 1)
        return host, int(port)
    else:
        return None, int(s)

def server(port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", port))
    logging.info("Server listening on UDP *:%d", port)
    while True:
        data, addr = sock.recvfrom(4096)
        msg = data.decode('utf-8', 'ignore')
        logging.info("Received from %s: %r", addr, msg)
        sock.sendto(data, addr)          # 回显

def client(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    target = (host, port)
    logging.info("Client target UDP %s:%d (type message and press Enter)", host, port)
    while True:
        try:
            text = input(">>> ")
        except (EOFError, KeyboardInterrupt):
            print("\nBye")
            break
        if not text:
            continue
        sock.sendto(text.encode('utf-8'), target)
        sock.settimeout(2)
        try:
            data, _ = sock.recvfrom(4096)
            logging.info("Server echoed: %r", data.decode('utf-8', 'ignore'))
        except socket.timeout:
            logging.debug("No echo within 2s")

def main():
    if len(sys.argv) != 2:
        usage()
    addr_str = sys.argv[1]
    host, port = parse_addr(addr_str)

    LOG_FMT = "%(asctime)s [%(levelname)s] %(message)s"
    logging.basicConfig(level=logging.INFO, format=LOG_FMT)
    if host is None:
        # 纯数字端口 -> 服务端
        server(port)
    else:
        # host:port -> 客户端
        client(host, port)


if __name__ == "__main__":
    main()