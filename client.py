import tkinter as tk
from window_login import *
from RequestProtocol import *
from client_socket import *
from threading import *
from config import *
from tkinter.messagebox import *
from window_chat import *


class Client(object):
    def __init__(self):
        self.window=WindowLogin()
        self.window.on_reset_button_clicked(self.clear_inputs)
        self.window.on_login_button_clicked(self.send_login_data)
        #initalize chat window

        self.chat_window=WindowChat()
        self.chat_window.withdraw()
        self.chat_window.on_send_button(self.send_chat_data)
        self.conn=ClientSocket()

        self.username=""

    def startup(self):
        self.conn.connect()
        Thread(target=self.response_handle).start()
        self.window.mainloop()

    def clear_inputs(self):
        self.window.clear_username()
        self.window.clear_password()
    def send_login_data(self):
        username=self.window.get_username()
        password=self.window.get_password()
        request_text=RequestProtocol.request_login_result(username,password)
        print("sent to server:"+request_text)

        self.conn.send_data(request_text)
        recv_data=self.conn.recv_data()
        print("recvd data:"+recv_data)
    def send_chat_data(self):
        """
        获取输入框内容
        :return:
        """
        message=self.chat_window.get_inputs()
        self.chat_window.clear_inputs()

        #拼接
        request_data=RequestProtocol.request_chat(self.username,message)
        self.conn.send_data(request_data)

        self.chat_window.append_message('I',message)
        

    def response_handle(self):
        """
        不断接收服务器的新消息
        :return:
        """
        while True:
            recv_data=self.conn.recv_data()
            print("receive a message from server"+recv_data)
            response_data=self.parse_response(recv_data)
            if response_data['response_id']==RESPONSE_LOGIN_IN_RESULT:
                self.response_login_handle(response_data)
            elif response_data['response_id']==RESPONSE_CHAT:
                self.reponse_chat_handle(response_data)

    @staticmethod
    def parse_response(recv_data):
        """
        :param recv_data:
        :return: true 1001|success.fail|nickname|account
        """
        response_data_list=recv_data.split(DELIMITER)

        response_data=dict()
        response_data['response_id']=response_data_list[0]
        if response_data["response_id"]==RESPONSE_LOGIN_IN_RESULT:
            response_data["result"]=response_data_list[1]
            response_data["nickname"]=response_data_list[2]
            response_data["username"]=response_data_list[3]

        elif response_data["response_id"]==RESPONSE_CHAT:
            response_data["nickname"]=response_data_list[1]
            response_data["message"]=response_data_list[2]

        return response_data
    def response_login_handle(self,response_data):
        print("received login request")
        result=response_data['result']
        #failure
        if result=='0':
            showinfo("tips:","login failed\n"+"wrong username or"+"wrong password\n")
            print("login failed")
            return
        nickname=response_data['nickname']
        username=response_data['username']
        showinfo("tips:","login success!\n"+"welcome,\t"+nickname)
        self.chat_window.set_title(nickname)
        self.chat_window.update()
        self.chat_window.deiconify()
        self.window.withdraw()


    def response_chat_handle(self,response_data):
        print("received chat request")
        sender=response_data['nickname']
        message=response_data['message']
        self.chat_window.append_message(sender,message)


if __name__ == '__main__':
    client=Client()
    client.startup()
