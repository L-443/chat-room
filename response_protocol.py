from config import *

class Response_protocol(object):
    @staticmethod
    def response_login_result(res:bool,nickname:str,username:str):
        """
        :param res: login in result, 0 means fail , 1 means success
        :param nickname: user's nickname,if failure,empty
        :param username: user's account
        :return: result protocol sent to user
        """
        return DELIMITER.join([RESPONSE_LOGIN_IN_RESULT,res,nickname,username])

    @staticmethod
    def response_chat(nickname,messages):
        """
        :param nickname: user's nickname,if failure,empty
        :param nickname:
        :param messages:
        :return: list
        """
        return DELIMITER.join([RESPONSE_CHAT,nickname,messages])
