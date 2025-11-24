import sys
import os
# 获取当前脚本所在目录的父级目录（即 YOLO11_PROJECT 根目录）
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.abspath(project_root))
# 存储图片检测结果
from myutils import MySQLUtil


def save_result(data):
    
    '''
        存入数据库
        这里是数据库的存储操作，我们需要手动的管理事物
        1、如果操作的数据库代码没有问题 就提交
        2、如果操作的代码有问题 就回滚
    '''
    conn = MySQLUtil.get_conn()
    cur = conn.cursor()
    '''
        定义SQL 插入语句的SQL格式
        insert into 表名 values
    '''
    try:
        sql = "insert into `records` values(NULL,%s,%s,%s,%s,%s,now())"
        cur.execute(sql, data)
    except Exception as e:
        print(e)
    finally:
        MySQLUtil.close_conn(cur, conn)



#统计数据库中一共多少条数据   使用查询语句结合mysql中的函数count实现
def get_total():
    conn = MySQLUtil.get_conn()
    cur = conn.cursor()
    #计算一共有多少数据
    sql = "select count(*) from `records`;"
    cur.execute(sql)
    result = cur.fetchall()
    MySQLUtil.close_conn(cur, conn)
    return result[0][0]


#获取数据库中的指定页数据 使用到查询语句结合mysql中的limit关键字实现
'''
    page:当前页码  
    size:每页显示多少条数据
'''
def find_data(page,size):
    conn = MySQLUtil.get_conn()
    cur = conn.cursor()
    start = (page - 1) * size
    #计算一共有多少数据
    sql = "select * from `records` limit %s,%s;"
    cur.execute(sql,[start,size])
    result = cur.fetchall()
    MySQLUtil.close_conn(cur, conn)
    return result

# 可视化 ---柱状图
def load_bar():
    conn = MySQLUtil.get_conn()
    cur = conn.cursor()
    #计算一共有多少数据
    sql = "SELECT `create_time`,`conf` FROM `records` ORDER BY `conf` DESC LIMIT 5;"
    cur.execute(sql)
    result = cur.fetchall()
    MySQLUtil.close_conn(cur, conn)
    return result
# 可视化 ---当前柱状图
def load_current_bar():
    conn = MySQLUtil.get_conn()
    cur = conn.cursor()
    #计算一共有多少数据
    sql = "SELECT `result` FROM `records` ORDER BY `create_time` DESC LIMIT 1;"
    cur.execute(sql)
    result = cur.fetchall()
    MySQLUtil.close_conn(cur, conn)
    return result

# 可视化 ---饼状图
def load_pie():
    conn = MySQLUtil.get_conn()
    cur = conn.cursor()
    #计算一共有多少数据
    sql = "SELECT `create_time`,`conf` FROM `records` ORDER BY `conf` DESC LIMIT 5;"
    cur.execute(sql)
    result = cur.fetchall()
    MySQLUtil.close_conn(cur, conn)
    return result

if __name__ == '__main__':
    print(load_bar())