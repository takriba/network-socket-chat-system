import socket

HOST = "127.0.0.1"
PORT = 5050


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"Server listening on {HOST}:{PORT}")
        conn, addr = server.accept()
        with conn:
            print(f"Connected by {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                message = data.decode("utf-8")
                print("Client:", message)
                if message.lower() == "exit":
                    break
                response = f"Server received: {message}"
                conn.sendall(response.encode("utf-8"))


if __name__ == "__main__":
    start_server()
