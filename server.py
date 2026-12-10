import socket

def start_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Get the local machine name
    host = '127.0.0.1'  # localhost
    port = 12345

    server_socket.bind((host, port))  # Bind the socket to the port
    server_socket.listen(5)  # Listen for incoming connections

    print("Server is listening...")

    while True:
        # Establish a connection
        client_socket, addr = server_socket.accept()
        print(f"Got a connection from {addr}")

        # Receive data from the client
        data = client_socket.recv(1024).decode('utf-8')
        print(f"Received from client: {data}")

        # Send a response to the client
        response = "Thank you for connecting"
        client_socket.send(response.encode('utf-8'))

        # Close the connection with the client
        client_socket.close()

# Start the server
start_server()