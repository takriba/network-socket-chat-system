import socket

HOST = "127.0.0.1"
PORT = 5050


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print("Connected to server. Type 'exit' to quit.")
        while True:
            message = input("You: ")
            client.sendall(message.encode("utf-8"))
            if message.lower() == "exit":
                break
            data = client.recv(1024)
            print(data.decode("utf-8"))


if __name__ == "__main__":
    start_client()
