import socket
from client import BaseClient

class TCPClient(BaseClient):
    def __init__(self, host, port, packet_size, rate, duration, timeout=2):
        super().__init__(host, port, packet_size, rate, duration)
        self.timeout = timeout

    def send_packet(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                sock.connect((self.host, self.port))

                payload = b"x" * self.packet_size
                sock.sendall(payload)

                data = sock.recv(1024)

                return True if data else False

        except Exception as e:
            print(f"TCP Error: {e}")
            return False
