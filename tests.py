import unittest
from metrics import Metrics

class TestMetrics(unittest.TestCase):

    def test_metrics_compute(self):
        m = Metrics()
        m.add_client_stats({"sent": 10, "received": 8, "latencies": [0.1, 0.2]})
        m.add_client_stats({"sent": 5, "received": 5, "latencies": [0.05]})

        result = m.compute()

        self.assertEqual(result["sent"], 15)
        self.assertEqual(result["received"], 13)
        self.assertEqual(result["loss"], 2)
        self.assertTrue(result["avg_latency"] > 0)

if __name__ == "__main__":
    unittest.main()
