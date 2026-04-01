import pymysql

class SqlTool:
    def __init__(self,host,port,user,password,database):
        self.host=host
        self.port=port
        self.user=user
        self.password=password
        self.database=database
        
   # 获取连接和游标对象的方法
    def get_connect(self):
        # 1、创建对数据库连接
# ---> 就好比:你走到了图书馆的大门
        connect=pymysql.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database
        )
        # 2、创建执行SQL语句的对象(叫做游标)
        # --->就好比:你走到服务窗口,找到一个服务员小姐姐
        cursor=connect.cursor()
        return connect,cursor
    
    
    
    # 关闭游标和连接
    def close_connect(self,cursor,connect):
        # 5、关闭游标
# --->就好比:你完事了,对小姐姐说886
        cursor.close()
        # 6、关闭连接
        # --->就好比:你走出了图书馆的大门
        connect.close()
        
    # 对数据的增删改
    
    def execute(self,sql):
        connect,cursor= self.get_connect()
        cursor.execute(sql)
        connect.commit()
        self.close_connect(cursor,connect)
        
    # 对数据的查询
    def query_data(self,sql):
        connect,cursor=self.get_connect()
        cursor.execute(sql)
        res=cursor.fetchall()
        self.close_connect(cursor,connect)
        return res