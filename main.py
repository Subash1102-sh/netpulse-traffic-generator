import argparse
from tcp_client import TCPClient
from udp_client import UDPClient
from controller import Controller


def parse_args():
    parser = argparse.ArgumentParser(description="NetPulse Traffic Generator")

    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=9000)
    parser.add_argument("--protocol", type=str, choices=["tcp", "udp"], default="tcp")
    parser.add_argument("--clients", type=int, default=5)
    parser.add_argument("--packet_size", type=int, default=1024)
    parser.add_argument("--rate", type=int, default=10)
    parser.add_argument("--duration", type=int, default=10)

    return parser.parse_args()


def main():
    args = parse_args()

    clients = []

    for _ in range(args.clients):
        if args.protocol == "tcp":
            client = TCPClient(
                args.host,
                args.port,
                args.packet_size,
                args.rate,
                args.duration
            )
        else:
            client = UDPClient(
                args.host,
                args.port,
                args.packet_size,
                args.rate,
                args.duration
            )

        clients.append(client)

    controller = Controller(clients)
    metrics = controller.start()

    result = metrics.compute()

    print("\n=== Traffic Test Results ===")
    for k, v in result.items():
        print(f"{k}: {v}")

    metrics.export_csv("results.csv")
    print("\nResults saved to results.csv")


if __name__ == "__main__":
    main()
