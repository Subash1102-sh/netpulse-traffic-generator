import csv
import time

class Metrics:
    def __init__(self):
        self.start_time = time.time()
        self.clients_stats = []

    def add_client_stats(self, stats):
        self.clients_stats.append(stats)

    def compute(self):
        total_sent = sum(c["sent"] for c in self.clients_stats)
        total_received = sum(c["received"] for c in self.clients_stats)
        all_latencies = []

        for c in self.clients_stats:
            all_latencies.extend(c.get("latencies", []))

        duration = time.time() - self.start_time
        avg_latency = sum(all_latencies) / len(all_latencies) if all_latencies else 0
        throughput = total_received / duration if duration > 0 else 0
        loss = total_sent - total_received

        return {
            "sent": total_sent,
            "received": total_received,
            "loss": loss,
            "avg_latency": avg_latency,
            "throughput": throughput
        }

    def export_csv(self, filename="results.csv"):
        result = self.compute()
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(result.keys())
            writer.writerow(result.values())
