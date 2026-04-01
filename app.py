from flask import Flask,request,render_template
from module.my_dbmodule import SqlTool
import module.user as user
import module.nav as nav
import json
from flask_cors import CORS

# 用falsk类实例化对象
#http://127.0.0.1:5000/first
app = Flask(__name__)
CORS(app,resources=r'/*')
#
# 用定义好的数据库工具实例化数据库对象
db=SqlTool(host='localhost',port=3306,user='root',password='root',database='dbxq')

# 写一个测试网页,能显示就说明后端成功
@app.route('/first',methods=['GET'])
def first():
    return '项目，启动！！'


# 写一个路由，显示登录界面
#http://127.0.0.1:5000/loginpage
@app.route('/loginpage')
def login_page():
    return render_template('登陆界面.html')

# 写一个路由，显示注册界面
#http://127.0.0.1:5000/registepage
@app.route('/registepage')
def regist_page():
    return render_template('注册界面.html')

# 写一个路由，显示登录成功界面
#http://127.0.0.1:5000/success
@app.route('/success')
def success():
    return render_template('index.html')


#==========================
#       用户功能接口
#==========================

# 注册接口
#http://127.0.0.1:5000/reg
@app.route('/reg',methods=['POST'])
def register():
    return user.register(db,request)
    

# 登录接口
@app.route('/login',methods=['POST'])
def login():
    return user.login(db,request)
          
        

# 更改密码接口
@app.route('/forget',methods=['POST'])
def forget():
    return user.forget(db,request)





#==========================
#       导航功能接口
#==========================

# 获取导航列表
#http://127.0.0.1:5000/nav/list
@app.route('/nav/list',methods=['GET'])
def nav_list():
    return nav.nav_list(db)

# 增加导航接口
@app.route('/nav/add',methods=['POST'])
def nav_add():
    return nav.nav_add(db,request)



# 删除导航接口
@app.route('/nav/del',methods=['POST'])
def nav_del():
    return nav.nav_del(db,request)





if __name__=='__main__':
    app.run(debug=True)
