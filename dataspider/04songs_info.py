# _*_ coding:utf-8 _*_
# 开发团队: Mavericks
# 开发人员：Maverick·Ming
# 开发IDE： PyCharm
#   项目名：网易云音乐数据可视化
#   文件名：04songs_info.py
# 开发时间：2021/4/8 9:47

import random
import sqlite3
import json
import time
import re
import requests

"""
此模块负责爬取歌曲的基本信息
"""

# 代理池的维护
good_proxies = ['110.179.67.*:*', '114.215.95.*:*', '119.28.152.*:*', '123.161.16.*:*',
                '139.224.80.*:*', '202.38.92.*:*', '218.20.54.*:*', '112.250.65.*:*',
                '120.77.254.*:*', '122.72.18.*:*', '221.228.17.*:*', '124.237.83.*:*',
                '123.138.89.*:*', '121.234.34.*:*', '115.213.63.*:*', '121.201.33.*:*']


# 封装一个headers函数，返回headers表头提供浏览器伪装
def get_header():
    agents = [
        'Mozilla/5.0 (Windows NT 6.0; WOW64) AppleWebKit/537.35 (KHTML, like Gecko) Chrome/63.0.3239.130 Safari/537.36'
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.100 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 13_3_1 like Mac OS X; zh-CN) AppleWebKit/537.51.1 (KHTML, like Gecko) Mobile/17D50 UCBrowser/12.8.2.1268 Mobile AliApp(TUnionSDK/0.1.20.3)',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.116 Safari/537.36',
        'Mozilla/5.0 (Linux; Android 8.1.0; OPPO R11t Build/OPM1.171019.011; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/76.0.3809.89 Mobile Safari/537.36 T7/11.19 SP-engine/2.15.0 baiduboxapp/11.19.5.10 (Baidu; P1 8.1.0)',
        'Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.108 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 13_3_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 SP-engine/2.14.0 main%2F1.0 baiduboxapp/11.18.0.16 (Baidu; P2 13.3.1) NABar/0.0',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/64.0.3282.140 Safari/537.36 Edge/17.17134',
        'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 12_4_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/7.0.10(0x17000a21) NetType/4G Language/zh_CN',
        'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/74.0.3729.169 Safari/537.36',
        'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.108 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/55.0.2883.87 Safari/537.36',
        'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/74.0.3729.108 Safari/537.36',
        'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.106 Safari/537.36'
    ]
    index = random.randint(0, 14)
    # 开局伪装浏览器:为了避免爬取评论时，重复用一个User-Agent，用多个Agent随机切换访问服务器。
    headers = {
        'Host': 'music.163.com',
        'User-Agent': agents[index]
    }
    return headers


def get_info(the_id):
    """
    获取用户注册时间
    """
    data = {}  #
    url = 'http://music.163.com/api/song/detail/?id={ID}&ids=%5B{ID}%5D'.format(ID=the_id)
    response = requests.get(url=url, headers=get_header())
    # 将字符串转为json格式
    js = json.loads(response.text)
    if js['code'] == 200:
        # 由于songs:[{keys:values}],所以得先将列表里的字典取出来
        list_content = js['songs']
        js = list_content[0]
        # 歌曲id
        data['song_id'] = the_id
        # 歌名
        data['song_name'] = js['name']
        data['song_name'] = data['song_name'].replace('"', '')
        # 别名
        alias = js['alias']
        if str(alias) == '[]':
            data['alias'] = ' '
        else:
            data['alias'] = alias[0]
            data['alias'] = data['alias'].replace('"', '')
        # 歌曲时长/秒
        data['playTime'] = int(js['duration'] / 100)
        # 由于演唱家可能有多个，所以artists:[{keys:values}],得先将列表里的字典取出来
        artists = js['artists'][0]
        # 演唱家
        data['artists_name'] = artists['name']
        data['artists_name'] = data['artists_name'].replace('"', '')
        # 演唱家id
        data['artists_id'] = artists['id']
        # 专辑名
        data['album_name'] = js['album']['name']
        data['album_name'] = data['album_name'].replace('"', '')
        # 专辑id
        data['album_id'] = js['album']['id']
        # 专辑大小
        data['album_size'] = js['album']['size']
        # 专辑图片
        data['album_img'] = js['album']['picUrl']
        # 专辑发布时间
        data['publishTime'] = js['album']['publishTime']
        # date = time.localtime(int(str(js['album']['publishTime'])[:10]))
        # data['publishTime'] = time.strftime("%Y-%m-%d %H:%M:%S", date)
        # 专辑发行公司
        data['publishCompany'] = js['album']['company']
        # 录制版本
        data['publishSubType'] = js['album']['subType']
        # 评论位置id
        data['commentThreadId'] = js['commentThreadId']
        # 歌词
        data['lyric'] = get_lyric(the_id)
    elif js['code'] == -460:
        print('您已触发反爬，可能无法继续根据api解析json数据！请想办法解决！或者用selenium爬取')
        exit()
    else:  # 可能用户注销了，找不到用户，或者被反爬虫了。
        # 歌曲id
        data['song_id'] = the_id
        # 歌名
        data['song_name'] = ' '
        # 别名
        data['alias'] = ' '
        # 歌曲时长/秒
        data['playTime'] = '0'
        # 演唱家
        data['artists_name'] = ' '
        # 演唱家id
        data['artists_id'] = '0'
        # 专辑名
        data['album_name'] = ' '
        # 专辑id
        data['album_id'] = '0'
        # 专辑大小
        data['album_size'] = '0'
        # 专辑图片
        data['album_img'] = ' '
        # 专辑发布时间
        data['publishTime'] = '0'
        # 专辑发行公司
        data['publishCompany'] = ' '
        # 录制版本
        data['publishSubType'] = ' '
        # 评论位置id
        data['commentThreadId'] = ' '
        # 歌词
        data['lyric'] = get_lyric(the_id)
    print(data['song_name'], data['artists_name'])
    return data


def get_lyric(user_id):
    """
    获取用户注册时间
    """
    data = {}  #
    url = 'https://music.163.com/api/song/lyric?id={ID}&lv=1&kv=1&tv=-1'.format(ID=user_id)
    response = requests.get(url=url, headers=get_header())
    # 将字符串转为json格式
    js = json.loads(response.text)
    if js['code'] == 200:
        try:
            # 歌曲歌词
            lyric = js['lrc']['lyric']
            # 有时候lyric是null
            # print(lyric)
            if lyric == 'None':
                return 'no lyric'
            # 解析后的歌词发现每行歌词前面有时间节点，将它进行美化一下：
            pattern = '\\(.*?\\)|\\{.*?}|\\[.*?]'
            lyric = re.sub(pattern, "", lyric)  # 用正则表达式将时间剔除
            lyric = lyric.replace('"', ' ')
        except Exception as e:
            return 'no lyric'
    elif js['code'] == -460:
        print('您已触发反爬，可能无法继续根据api解析json数据！请想办法解决！或者用selenium爬取')
        exit()
    else:  # 可能没有人做歌词，找不到用户，或者被反爬虫了。
        # 无匹配歌词
        lyric = 'no lyric'
    return lyric


def save_info(db_path, data):
    """
    保存歌曲详情
    :param db_path: 数据库路径
    :param data: 爬取到的歌曲信息
    :return: none
    """
    # # 表名
    table = "songs_info"
    # 中文段数据需要加上双引号
    data['song_name'] = '"' + data['song_name'] + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['alias'] = '"' + data['alias'] + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['artists_name'] = '"' + data['artists_name'] + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['album_name'] = '"' + str(data['album_name']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['album_img'] = '"' + str(data['album_img']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['publishCompany'] = '"' + str(data['publishCompany']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['publishSubType'] = '"' + str(data['publishSubType']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['commentThreadId'] = '"' + str(data['commentThreadId']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    data['lyric'] = '"' + str(data['lyric']) + '"'  # 在内容前后加上"",才符合sql语句的规则
    # 以下是可复用代码
    keys = ', '.join(data.keys())  # 列的字段
    values = ', '.join(['%s'] * len(data))  # 行字段'
    # 插入数据
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    sql = 'INSERT INTO {table}({keys}) VALUES ({values})'.format(table=table, keys=keys, values=values)
    # 将字段的value转化为元祖存入
    cur.execute(sql % tuple(data.values()))
    conn.commit()
    cur.close()
    conn.close()
    # print('成功！将1个歌单详情信息保存到数据库！')


def has_spider(db_path):
    # 如果换表该这两个就好
    table_name = 'songs_info'
    column_name = 'count(id)'
    # 以下是可复用代码
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    sql = 'select {column} from {table}'.format(table=table_name, column=column_name)
    data = cur.execute(sql)
    a = 0
    for item in data:
        for i in item:
            a = int(i)
    cur.close()
    conn.close()
    return a


def get_song_info(db_path, id_list):
    # 以下是可复用代码
    spider_count = has_spider(db_path)
    print('上次已爬取', spider_count, '条！')
    start_page = 0
    for the_id in id_list:
        if start_page < spider_count:  # 如果爬取出错，在上次爬取的地方继续开始
            start_page += 1  # 如已爬取8条，就设置count<8，这样每次重来都不需要重新爬取
            continue  # 但是需要将init()注释掉
        time.sleep(random.randint(3, 5))
        start_page += 1  # 一爬取一页，累加1
        print('完成！正在爬取第', start_page, '条！', the_id, end=' --> ')
        data = get_info(the_id)  # 获取歌曲信息
        save_info(db_path, data)  # 保存歌曲信息


def read_song_id(db_path):
    """
    此函数从数据表playlist里读取author_id,
    以便后期快速访问各个歌单、创作者页面，爬取信息。
    :param db_path: 数据库位置
    :return sql_list: 返回歌单id，歌单url，作者id，作者url
    """
    # 每次需要读取一列id内容直接改这两个即可
    colm_name = 'song_id'
    table_name = 'songs'
    time_span = 5  # 在get_info函数中设置的时间间隔
    # 以下是可复用代码
    id_list = []  # 保存读取出的信息
    list_count = 0  # 累加器，记录读取的条数
    conn = sqlite3.connect(db_path)  # 连接数据库
    cur = conn.cursor()  # 获取操作数据库的游标
    # 创建数据库
    sql = "select {colm_name} from {table_name}".format(colm_name=colm_name, table_name=table_name)
    sql_result = cur.execute(sql)  # 列表嵌套元组
    for item in sql_result:
        for url in item:
            id_list.append(url)  # 提取数据为一维，方便操作
            list_count += 1
    cur.close()
    conn.close()
    has_data = has_spider(db_path)
    print('从表', table_name, '中读取', colm_name, '成功！共', list_count, '条数据！')
    if has_data == list_count:
        print('发现已爬取的歌曲信息条数与需要爬取的一致，完整，停止爬取。')
        exit()
    # 估算爬取剩余时间
    pre_time = (list_count - has_data) * time_span  # 预算还要多久
    if pre_time < 3600:  # 小于1小时，单位分钟
        print(f'预计仍需要爬取 {round(pre_time/60, 2)} minutes！')
    elif pre_time < 3600 * 24:  # 小于1天，单位小时
        print(f'预计仍需要爬取 {round(pre_time/3600, 2)} hours！')
    else:
        print(f'预计仍需要爬取 {round(pre_time/(3600*24), 2)} days！')
    return id_list


# 初始化数据库,创建数据库
def init_db(path):
    """
    被main直接调用，在爬取信息之前，调用此函数创建数据表table
    :param path: 数据库位置
    :return: none
    """
    # 创建表只需要更改这两个变量
    table_name = 'songs_info'
    colm_name = '''
        id          integer
        primary key autoincrement,
        song_id numeric,
        song_name text,
        alias text,
        playTime numeric,
        artists_name text,
        artists_id numeric,
        album_name text,
        album_id numeric,
        album_size numeric,
        album_img  text,
        publishTime numeric,
        publishCompany  text,
        publishSubType  text,
        commentThreadId  text,
        lyric text'''
    # 以下是可复用代码
    conn = sqlite3.connect(path)  # 连接数据库
    c = conn.cursor()  # 获取操作数据库的游标
    sql = 'drop table if exists {name};'.format(name=table_name)
    c.execute(sql)  # 如果已存在表songs，删除
    sql = 'create table {name}({colm_name});'.format(name=table_name, colm_name=colm_name)
    c.execute(sql)  # 创建表songs
    conn.commit()
    conn.close()
    print('创建/初始化数据表', table_name, '成功！')


def main():  # 整体工作流程
    """
    所有操作流程，按照此函数指定的顺序执行
    :return: none
    """
    # 初始化数据库
    db_path = '../data/NEC_Music.db'
    # init_db(db_path)
    # 打开数据库，读取url
    id_list = read_song_id(db_path)
    # 根据url获取所有歌单的详情
    get_song_info(db_path, id_list)

    # 测试部分
    # save_author_info(db_path, get_user(565647037))


# 程序入口，确保程序执行的流程
if __name__ == '__main__':  # 当程序被调用执行时, 按照此语句入口的顺序执行程序，不至于乱序调用
    # 调用函数
    main()
