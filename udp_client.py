import socket
from client import BaseClient

class UDPClient(BaseClient):
    def __init__(self, host, port, packet_size, rate, duration, timeout=2):
        super().__init__(host, port, packet_size, rate, duration)
        self.timeout = timeout

    def send_packet(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
                sock.settimeout(self.timeout)

                payload = b"x" * self.packet_size
                sock.sendto(payload, (self.host, self.port))

                data, _ = sock.recvfrom(1024)
                return True if data else False

        except Exception as e:
            print(f"UDP Error: {e}")
            return False
