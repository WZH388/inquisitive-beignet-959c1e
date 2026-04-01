import json

# 注册接口
def register(db,request):
#   从请求中获取用户名和密码
    username=request.form.get('username')
    password=request.form.get('password')
#  后端验证：判断不合理的用户名和密码
    if username is None or len(username)<=0:
        return json.dumps({'code':400,'msg':'注册失败，用户名不能为空'})
    if password is None or len(password)<=0:
        return json.dumps({'code':400,'msg':'注册失败，密码不能为空'})
    
    # 先查询一下数据库中是否已经存在该用户
    sql=f'''select*from users where loginName='{username}';'''
    res=db.query_data(sql)
    
    # 如果res不为空，就说明有已存在的用户，反之可以注册
    if res:
        return json.dumps({'code':400,'msg':'注册失败用户已存在'})
    sql=f'''insert into users(loginName,loginPwd) values('{username}','{password}');'''
    db.execute(sql)
    return json.dumps({'code':200,'msg':'注册成功'})

# 登录接口
def login(db,request):
    #   从请求中获取用户名和密码
    username=request.form.get('username')
    password=request.form.get('password')
     # 先查询一下数据库中是否已经存在该用户
    sql=f'''select*from users where loginName='{username}';'''
    res=db.query_data(sql)
    
    if res:
        sql2=f'''select*from users where loginName='{username}' and loginPwd='{password}';'''
        res2=db.query_data(sql2)
        if res2:
            return json.dumps({'code':200,'msg':'登录成功'})
        else:
            return json.dumps({'code':400,'msg':'登录失败，密码错误'})
    else:
        return json.dumps({'code':400,'msg':'登录失败，该用户不存在'}) 
    
# 更改密码接口 
def forget(db,request):
     #   从请求中获取用户名和密码
    username=request.form.get('username')
    password=request.form.get('password')
    news_password=request.form.get('news_password')
     # 先查询一下数据库中是否已经存在该用户
    sql=f'''select*from users where loginName='{username}' and loginPwd='{password}';'''
    res=db.query_data(sql)
   
    if res:
        sql3=f'''update users set loginPwd='{news_password}' where loginName='{username}';'''
        db.execute(sql3)
        return json.dumps({'code':200,'msg':'更改成功'})

    else:
        return json.dumps({'code':400,'msg':'更改失败，密码错误或该用户不存在'})