import socket
from generated_codec import VehicleTelemetry

def run_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 65432))
    server_socket.listen(1)
    print("Serwer uruchomiony...")

    conn, addr = server_socket.accept()
    print(f"Polaczenie z: {addr}")

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            
            telemetry, _ = VehicleTelemetry.deserialize(data)
            
            print("--- Dane ---")
            print(f"ID: {telemetry.vehicle_id}")
            print(f"Predkosc: {telemetry.speed}")
            print(f"Bateria: {telemetry.battery_level}")
            print(f"Status: {telemetry.status_msg}")
            
    except Exception as e:
        print(f"Blad: {e}")
    finally:
        conn.close()
        server_socket.close()

if __name__ == "__main__":
    run_server()