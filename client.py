import socket
import time
from generated_codec import VehicleTelemetry

def run_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 65432))

    data_to_send = [
        VehicleTelemetry(1, 50.0, 99, "Start"),
        VehicleTelemetry(1, 92.4, 95, "Jazda"),
        VehicleTelemetry(1, 0.0, 94, "Stop")
    ]

    for item in data_to_send:
        binary_data = item.serialize()
        client_socket.sendall(binary_data)
        time.sleep(1)

    client_socket.close()

if __name__ == "__main__":
    run_client()