import socket
import ssl

try:
    import ujson as json
except ImportError:
    import json


def _parse_url(url):
    if not (url.startswith("http://") or url.startswith("https://")):
        raise ValueError("API_BASE_URL debe comenzar con http:// o https://")
    secure = url.startswith("https://")
    remainder = url.split("://", 1)[1]
    if "/" in remainder:
        authority, path = remainder.split("/", 1)
        path = "/" + path
    else:
        authority, path = remainder, "/"
    if ":" in authority:
        host, port_text = authority.rsplit(":", 1)
        port = int(port_text)
    else:
        host, port = authority, 443 if secure else 80
    return secure, host, port, path


def post_reading(base_url, api_key, payload, timeout=15):
    secure, host, port, base_path = _parse_url(base_url)
    body = json.dumps(payload)
    address = socket.getaddrinfo(host, port, 0, socket.SOCK_STREAM)[0][-1]
    sock = socket.socket()
    sock.settimeout(timeout)
    try:
        sock.connect(address)
        if secure:
            sock = ssl.wrap_socket(sock, server_hostname=host)
        request = (
            "POST " + base_path.rstrip("/") + "/api/v1/readings HTTP/1.1\r\n"
            "Host: " + host + "\r\n"
            "Authorization: Bearer " + api_key + "\r\n"
            "Content-Type: application/json\r\n"
            "Content-Length: " + str(len(body)) + "\r\n"
            "Connection: close\r\n\r\n"
            + body
        )
        sock.send(request.encode())
        response = b""
        while True:
            chunk = sock.recv(512)
            if not chunk:
                break
            response += chunk
        status_line = response.split(b"\r\n", 1)[0]
        status = int(status_line.split()[1])
        return status, response
    finally:
        sock.close()
