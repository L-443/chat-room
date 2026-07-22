import socket


def test():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1',8080))
    while True:
        msg=input("Please input message:")
        client.send(msg.encode())
        recv_data=client.recv(1024)
        print(f"recv.data:{recv_data.decode()}")
    client.close()

if __name__=="__main__":
    test()
