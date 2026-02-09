import socket

HOST = "127.0.0.1"
PORT = 5000

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    print("Connected to server. Type messages (type 'exit' to quit)")

    while True:
        message = input("Client > ")
        if message.lower() == "exit":
            break

        client.send(message.encode())
        response = client.recv(1024).decode()
        print(f"Server > {response}")

    client.close()

if __name__ == "__main__":
    start_client()
