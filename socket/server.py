import socket

server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server_socket.bind(('localhost',12345))  #bind to localhost and port 12345

server_socket.listen(5)
print("Server is listening ....")

while True:

    client,address = server_socket.accept()
    print(f"Connection from {address} has been established.")

    client.send("Welcome to the server!".encode('utf-8'))

    client.close()