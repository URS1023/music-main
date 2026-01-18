# _*_ coding:utf-8 _*_
# 开发团队: Mavericks
# 开发人员：Maverick·Ming
# 开发IDE： PyCharm
#   项目名：网易云音乐数据可视化
#   文件名：03author_info.py
# 开发时间：2021/4/8 9:46
import random
import sqlite3
import json
import time
import requests

"""
此模块负责联合爬取，爬取歌单+歌单单主的内容
"""
# 开局伪装浏览器
headers = {
        'Host': 'music.163.com',
        'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/63.0.3239.132 Safari/537.36'
}


def get_user(user_id):
    """
    获取用户注册时间
    """
    data = {}  #
    url = 'https://music.163.com/api/v1/user/detail/' + str(user_id)
    response = requests.get(url=url, headers=headers)
    # 将字符串转为json格式
    js = json.loads(response.text)
    if js['code'] == 200:
        # 注册天数/云村 村龄
        data['createDays'] = js['createDays']
        # 用户id
        data['userId'] = user_id
        # 用户头像
        data['avatarUrl'] = js['profile']['avatarUrl']  # 头像
        # 用户名称
        data['nickname'] = js['profile']['nickname']
        data['nickname'].replace('"', '')
        # 用户等级
        data['level'] = js['level']
        # 性别
        if js['profile']['gender'] == 1:
            data['gender'] = '男'
        elif js['profile']['gender'] == 2:
            data['gender'] = '女'
        else:
            data['gender'] = '隐藏'
        # 动态数
        data['eventCount'] = js['profile']['eventCount']
        # 关注数
        data['follows'] = js['profile']['follows']
        # 粉丝数
        data['followeds'] = js['profile']['followeds']
        # 个人介绍
        data['signature'] = js['profile']['signature']  # 个人介绍
        data['signature'] = data['signature'].replace('"', '')
        # 城市
        data['province'] = js['profile']['province']  # 省
        data['city'] = js['profile']['city']  # 市
        # 年龄
        if int(js['profile']['birthday']) < 0:
            data['age'] = 0
        else:
            data['age'] = (2021 - 1970) - (int(js['profile']['birthday']) // (1000 * 365 * 24 * 3600))
        if int(data['age']) < 0:
            data['age'] = 0
        # 是否公开播放记录
        data['peopleCanSeeMyPlayRecord'] = js['peopleCanSeeMyPlayRecord']
        # 听歌累计数量
        data['listenSongs'] = js['listenSongs']
        # 创建的歌单数量
        data['playlistCount'] = js['profile']['playlistCount']
        # 歌单被订阅数量
        data['playlistBeSubscribedCount'] = js['profile']['playlistBeSubscribedCount']
    elif js['code'] == -460:
        print('您已触发反爬，可能无法继续根据api解析json数据！请想办法解决！或者用selenium爬取')
        exit()
    else:  # 可能用户注销了，找不到用户，或者被反爬虫了。
        # 注册天数/云村 村龄
        data['createDays'] = '0'
        # 用户id
        data['userId'] = '0'
        # 用户头像
        data['avatarUrl'] = ' '
        # 用户名称
        data['nickname'] = ' '
        # 用户等级
        data['level'] = '0'
        # 性别
        data['gender'] = '0'
        # 动态数
        data['eventCount'] = '0'
        # 关注数
        data['follows'] = '0'
        # 粉丝数
        data['followeds'] = '0'
        # 个人介绍
        data['signature'] = ' '
        # 城市
        data['province'] = ' '
        data['city'] = ' '
        # 年龄
        data['age'] = '0'
        # 是否公开播放记录
        data['peopleCanSeeMyPlayRecord'] = '0'
        # 听歌累计数量
        data['listenSongs'] = '0'
        # 创建的歌单数量
        data['playlistCount'] = '0'
        # 歌单被订阅数量
        data['playlistBeSubscribedCount'] = '0'
    print(data['nickname'], data['signature'])
    return data


def save_author_info(db_path, data):
    # 插入数据
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    data['avatarUrl'] = '"' + data['avatarUrl'] + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['nickname'] = '"' + data['nickname'] + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['signature'] = '"' + data['signature'] + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['province'] = '"' + str(data['province']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['city'] = '"' + str(data['city']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['gender'] = '"' + str(data['gender']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    # # 表名
    table = "author_info"
    # 列的字段
    keys = ', '.join(data.keys())
    # 行字段'
    values = ', '.join(['%s']*len(data))
    sql = 'INSERT INTO {table}({keys}) VALUES ({values})'.format(table=table, keys=keys, values=values)
    # 将字段的value转化为元祖存入
    cur.execute(sql % tuple(data.values()))
    conn.commit()
    cur.close()
    conn.close()
    # print('成功！将1个歌单详情信息保存到数据库！')


def has_spider(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    sql = 'select count(id) from author_info'
    data = cur.execute(sql)
    a = 0
    for item in data:
        for i in item:
            a = int(i)
    cur.close()
    conn.close()
    return a


def get_author_info(db_path, author_id):
    has_crawl_page = has_spider(db_path)
    start_page = 0  # 记录开始的页数
    print('距离上次停止运行，已爬取', start_page, '条!')
    for the_id in author_id:
        if start_page < has_crawl_page:  # 如果爬取出错，在上次爬取的地方继续开始
            start_page += 1  # 如已爬取8条，就设置count<8，这样每次重来都不需要重新爬取
            continue  # 但是需要将init()注释掉
        # time.sleep(random.randint(1, 2))
        print('完成！已爬取', start_page, '条！', end=' ')
        start_page += 1  # 一爬取一页，累加1
        data = get_user(the_id)  # 获取歌单用户信息
        save_author_info(db_path, data)  # 保存歌单用户信息


def read_author_id(db_path):
    """
    此函数从数据表playlist里读取author_id,
    以便后期快速访问各个歌单、创作者页面，爬取信息。
    :param db_path: 数据库位置
    :return sql_list: 返回歌单id，歌单url，作者id，作者url
    """
    author_id_list = []  # 保存读取出的信息
    list_count = 0  # 累加器，记录读取的条数
    conn = sqlite3.connect(db_path)  # 连接数据库
    cur = conn.cursor()  # 获取操作数据库的游标
    # 创建数据库
    sql = "select author_id from playlist"
    sql_result = cur.execute(sql)  # 列表嵌套元组
    for item in sql_result:
        for url in item:
            author_id_list.append(url)  # 提取数据为一维，方便操作
            list_count += 1
    cur.close()
    conn.close()
    print('读取歌单url成功！共', list_count, '条数据！')
    if list_count == has_spider(db_path):
        print('已爬取所有id，结束运行！')
        exit()
    return author_id_list


# 初始化数据库,创建数据库
def init_db(path):
    """
    被main直接调用，在爬取信息之前，调用此函数创建数据表table
    :param path: 数据库位置
    :return: none
    """
    conn = sqlite3.connect(path)  # 连接数据库
    c = conn.cursor()  # 获取操作数据库的游标
    sql = '''drop table if exists author_info;'''
    c.execute(sql)  # 如果已存在表songs，删除
    sql = '''
    create table author_info(
    id          integer
    primary key autoincrement,
        createDays numeric,
        userId numeric,
        avatarUrl  text,
        nickname  text,
        level numeric,
        gender numeric,
        eventCount numeric,
        follows numeric,
        followeds numeric,
        signature text,
        province text,
        city text,
        age numeric,
        peopleCanSeeMyPlayRecord numeric,
        listenSongs numeric,
        playlistCount numeric,
        playlistBeSubscribedCount numeric
);'''
    c.execute(sql)  # 创建表songs
    conn.commit()
    conn.close()
    print('创建/初始化数据库表成功！')


def main():  # 整体工作流程
    """
    所有操作流程，按照此函数指定的顺序执行
    :return: none
    """
    # 初始化数据库
    db_path = '../data/NEC_Music.db'
    # init_db(db_path)  # 如果数据不完整，取消注释再启动
    # 打开数据库，读取url
    author_id = read_author_id(db_path)
    # 根据url获取所有歌单的详情
    get_author_info(db_path, author_id)

    # 测试部分
    # save_author_info(db_path, get_user(565647037))


# 程序入口，确保程序执行的流程
if __name__ == '__main__':  # 当程序被调用执行时, 按照此语句入口的顺序执行程序，不至于乱序调用
    # 调用函数
    main()