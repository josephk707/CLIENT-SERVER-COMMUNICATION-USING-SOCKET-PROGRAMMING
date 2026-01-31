import socket

c = socket.socket()
c.connect(("localhost", 12345))

c.send("Hello Server".encode())

reply = c.recv(1024).decode()
print("Server reply:", reply)

c.close()
