import time
from abc import ABC, abstractmethod

class BaseClient(ABC):
    def __init__(self, host, port, packet_size, rate, duration):
        self.host = host
        self.port = port
        self.packet_size = packet_size
        self.rate = rate
        self.duration = duration

        self.sent = 0
        self.received = 0
        self.latencies = []

    @abstractmethod
    def send_packet(self):
        """Protocol-specific send"""
        pass

    def run(self):
        end_time = time.time() + self.duration
        interval = 1 / self.rate if self.rate > 0 else 0

        while time.time() < end_time:
            start = time.time()
            success = self.send_packet()
            end = time.time()

            if success:
                self.received += 1
                self.latencies.append(end - start)

            self.sent += 1

            if interval > 0:
                time.sleep(max(0, interval - (end - start)))

    def get_stats(self):
        loss = self.sent - self.received
        avg_latency = sum(self.latencies)/len(self.latencies) if self.latencies else 0

        return {
            "sent": self.sent,
            "received": self.received,
            "loss": loss,
            "avg_latency": avg_latency
        }
