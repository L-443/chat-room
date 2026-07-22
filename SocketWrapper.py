

class SocketWrapper(object):
    """
    套接字包装类
    """
    def __init__(self,sock):
        self.sock=sock
    def recv_data(self):
        try:
            return self.sock.recv(1024).decode("utf-8")
        except:
            return ""

    def send_data(self,message):
        self.sock.send(message.encode())
    def close(self):
        self.sock.close()

