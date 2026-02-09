import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

def handle_client(client_socket, address):
    print(f"[CONNECTED] Client {address}")
    try:
        while True:
            message = client_socket.recv(1024).decode()
            if not message:
                break

            print(f"[RECEIVED] {address}: {message}")

            # System-level validation
            if message.lower() == "ping":
                response = "pong"
            else:
                response = "Message received and validated"

            client_socket.send(response.encode())

    except Exception as e:
        print(f"[ERROR] {address}: {e}")
    finally:
        client_socket.close()
        print(f"[DISCONNECTED] Client {address}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"Server running on {HOST}:{PORT}")

    while True:
        client_socket, address = server.accept()
        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, address)
        )
        client_thread.start()

if __name__ == "__main__":
    start_server()
