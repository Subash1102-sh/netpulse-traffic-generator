import threading
from metrics import Metrics

class Controller:
    def __init__(self, clients):
        self.clients = clients
        self.threads = []
        self.metrics = Metrics()

    def start(self):
        for client in self.clients:
            t = threading.Thread(target=client.run)
            self.threads.append(t)
            t.start()

        for t in self.threads:
            t.join()

        for client in self.clients:
            stats = client.get_stats()
            stats["latencies"] = client.latencies
            self.metrics.add_client_stats(stats)

        return self.metrics
