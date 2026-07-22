from pymysql import connect
from config import *

class DB(object):
    def __init__(self):
        self.conn=connect(host=DB_HOST,port=DB_PORT,database=DB_NAME,user=DB_USER,password=DB_PASS)
        self.cursor=self.conn.cursor()

    def close(self):
        self.cursor.close()
        self.conn.close()

    def get_one(self,sql):
        self.cursor.execute(sql)
        query_result = self.cursor.fetchone()
        if not(query_result):
            return None
        fields=[field[0] for field in self.cursor.description]
        return_data={}
        for field,value in zip(fields,query_result):
            return_data[field]=value
        return return_data



if __name__=='__main__':
    db=DB()
    data=db.get_one("select * from users WHERE user_name='user1'")
    print(data)
    db.close()