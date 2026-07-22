from threading import Thread
from time import sleep
from db import *
from ServerSocket import *
from SocketWrapper import SocketWrapper
from response_protocol import Response_protocol


class Server:
    """
    server
    """
    def __init__(self):
        self.server_socket=ServerSocket()
        ## create request id and function, related to the dictionary
        self.request_handle_function = {}
        # self.request_handle_function[REQUEST_LOGIN_IN] = self.request_login_handle
        # self.request_handle_function[REQUEST_CHAT] = self.request_chat_handle
        self.register(REQUEST_LOGIN_IN,self.request_login_handle)
        self.register(REQUEST_CHAT,self.request_chat_handle)
        self.clients={}
        self.db=DB()
    def register(self,request_id,request_function):
        self.request_handle_function[request_id] = request_function
    def startup(self):
        while True:
            print("Starting now...")
            soc,addr=self.server_socket.accept()
            #receive
            print("Received connection from",addr)
            client_sock=SocketWrapper(soc)
            #use wrapper to init an object
            t=Thread(target=self.request_handler,args=(client_sock,))
            t.start()

    def request_handler(self,client_sock):
        while True:
            msg=client_sock.recv_data()
            if not msg:
                self.remove_offline_user(client_sock)
                client_sock.close()
                break
            parse_data=self.parse_request_text(msg)

            handle_function=self.request_handle_function.get(parse_data["request_id"],None)
            if handle_function:
                handle_function(client_sock,parse_data)
            print(parse_data)

            client_sock.send_data("Server has received a message\t"+msg)

    def remove_offline_user(self,client_sock):
        print("Removing offline user")
        for username,info in self.clients.items():
            if info['sock']==client_sock:
                print(self.clients)
                del self.clients[username]
                print(self.clients)
                break

    def parse_request_text(self,recv_data):
        """

        :param recv_data:
        :return:
        登录信息：0001|username|password
        聊天信息: 0002|username|message
        """
        print("parsed user data\t"+recv_data)
        request_text=recv_data.split("|")
        #
        request_data={}
        request_data['request_id']=request_text[0]

        if request_data["request_id"]==REQUEST_LOGIN_IN:
            request_data["username"]=request_text[1]
            request_data["password"]=request_text[2]
        elif request_data["request_id"]==REQUEST_CHAT:
            request_data["username"]=request_text[1]
            request_data["message"]=request_text[2]

        return request_data

    def request_login_handle(self,client_sock,request_data):
        print("Request login handle")
        username=request_data["username"]
        password=request_data["password"]

        ret,nickname,username=self.check_user_login(username,password)

        if ret=='1':
            self.clients[username]={'sock':client_sock,'nickname':nickname}
        response_text=Response_protocol.response_login_result(ret,nickname,username)
        client_sock.send_data(response_text)

    def request_chat_handle(self,client_sock,request_data):
        print("has received chat message...")
        print("Processing chat message...")
        username=request_data["username"]
        message=request_data["message"]
        nickname=self.clients[username]['nickname']
        msg=Response_protocol.response_chat(nickname=nickname,messages=message)
        for u_name , info in self.clients.items():
            if username==u_name:
                continue
            info['sock'].send_data(msg)

    def check_user_login(self,username,password):
        """

        :param username: check whether username is valid
        :param password:check whether password is correct
        :return: message
        从数据库查询用户信息
        没有 有查询结果则有用户，若用户不存在，登陆失败
        """
        result=self.db.get_one("select * from users where user_name='%s'"%username)
        if not result:
            return '0','',''
        if password!=result['user_password']:
            return '0','',username
        return '1',result['user_nickname'],username











if __name__=="__main__":
    Server().startup()
