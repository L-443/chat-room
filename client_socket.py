import socket
from config import *

class ClientSocket(socket.socket):
    def __init__(self):
        super(ClientSocket,self).__init__(socket.AF_INET,socket.SOCK_STREAM)
        #tcp socket

    def connect(self):
        super(ClientSocket,self).connect((SERVER_IP,SERVER_PORT))

    def recv_data(self):
        return self.recv(1024).decode()
    def send_data(self,message):
        self.send(message.encode())


