import json
# 获取导航列表
def nav_list(db):
    #查询所有内容直接返回
    sql = 'select dName,dUrl from navigation;'
    res=db.query_data(sql)
    
    # 转换成json格式
    data = [{'name':i[0],'url':i[1]} for i in res]
    return json.dumps(data)


#增加导航接口
def nav_add(db,request):
    dName=request.form.get('dName')
    dUrl=request.form.get('dUrl')
    
    #先查询nav是否有dName
    sql=f'''select * from navigation where dName='{dName}';'''
    res=db.query_data(sql)
    
    if res:
        return json.dumps({'code':200,'msg':'添加失败，已存在该导航列表'})
    else:
        sql=f'''insert into navigation(dName,dUrl) values('{dName}','{dUrl}');'''
        db.execute(sql)
        return json.dumps({'code':200,'msg':'添加成功'})
    
    
    
 #删除导航接口
def nav_del(db,request):
    nav_id=request.form.get('id')
    
    #查询一下nav里面是否有要删除的id
    sql=f'''select * from navigation where id='{nav_id}';'''
    res=db.query_data(sql)
    
    # 如果存在 显示删除成功
    if res:
        #因为 navigation里的id 和 news里的navid 是外键关系，所以需要同时删除才行，单独删除会报错
        sql=f'''delete from news where navid='{nav_id}';'''
        db.execute(sql)
        sql=f'''delete from navigation where id='{nav_id}';'''
        db.execute(sql)
        
        return json.dumps({'code':'200','msg':'删除成功'})
    # 如果不存在 显示删除失败
    else:
        return json.dumps({'code':'400','msg':'删除失败,id不存在'})