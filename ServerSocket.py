import socket
from config import *

class ServerSocket(socket.socket):
    "socket"
    def __init__(self):
        super(ServerSocket,self).__init__(socket.AF_INET,socket.SOCK_STREAM)
        # tcp socket
        self.bind((SERVER_IP,SERVER_PORT))
        #bind ip and port
        self.listen(128)
        #listen mode
