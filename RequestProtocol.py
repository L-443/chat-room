from importlib.metadata import pass_none

from config import *


class RequestProtocol(object):
    @staticmethod
    def request_login_result(username:str,password:str)->str:
        return DELIMITER.join([REQUEST_LOGIN_IN,username,password])

    @staticmethod
    def request_chat(username:str,message:str)->str:
        """
        0002 | user1|msg
        :return:
        """
        return DELIMITER.join([REQUEST_CHAT,username,message])


