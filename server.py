import socket

s = socket.socket()   #create a socket object
s.bind(("localhost", 12345))  #bind to the port
s.listen(1) #enable the server to accept connections (1 connection at a time)

print("Server is waiting for client...")

conn, addr = s.accept() #accept a connection
print("Client connected:", addr)

msg = conn.recv(1024).decode()  #receive data from the client
print("Client says:", msg)

conn.send("Message received".encode()) #this line connects the server to the client

conn.close()
