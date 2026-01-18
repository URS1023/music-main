# _*_ coding:utf-8 _*_
# 开发团队: Mavericks
# 开发人员：Maverick·Ming
# 开发IDE： PyCharm
#   项目名：网易云音乐数据可视化
#   文件名：05comments_info.py
# 开发时间：2021/4/8 9:48

import random
import sqlite3
import json
import time
import re
import requests

"""
此模块主要负责爬取歌曲的评论信息(暂时只爬取热评)
"""

# # 代理池的维护
# good_proxies = ['110.179.67.*:*', '114.215.95.*:*', '119.28.152.*:*', '123.161.16.*:*',
#                 '139.224.80.*:*', '202.38.92.*:*', '218.20.54.*:*', '112.250.65.*:*',
#                 '120.77.254.*:*', '122.72.18.*:*', '221.228.17.*:*', '124.237.83.*:*',
#                 '123.138.89.*:*', '121.234.34.*:*', '115.213.63.*:*', '121.201.33.*:*']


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


def get_comments(song_id, page):
    """
    获取评论信息
    """
    url = 'http://music.163.com/api/v1/resource/comments/R_SO_4_{ID}?limit=20&offset={page}'.format(ID=song_id, page=page)
    response = requests.get(url=url, headers=get_header())
    all_comments_list = []

    # 随机停顿
    # time.sleep(random.randint(3, 4))
    # 将字符串转为json格式
    result = json.loads(response.text)
    if result['code'] == 200:
        """------------------------------------------精彩评论---------------------------------------"""
        hot_comments = result['hotComments']  # 获取精彩评论
        count_hot = 0  # 累计热评条数
        for hot_comment in hot_comments:
            comment_info = {}
            # 歌曲id
            comment_info['song_id'] = song_id
            # 歌曲评论总数
            comment_info['totalCount'] = result['total']
            # 用户ID
            comment_info['user_id'] = str(hot_comment['user']['userId'])
            # 用户名
            comment_info['user_name'] = hot_comment['user']['nickname'].replace('"', '').replace(u'\x00', ' ')
            # 评论内容
            comment_info['content'] = hot_comment['content'].strip().replace('"', '').replace(u'\xa0', ' ')\
                .replace(u'\n', ' ').replace(u'\x00', ' ')
            # 评论ID
            comment_info['comment_id'] = str(hot_comment['commentId'])
            # 评论点赞数
            comment_info['likeCount'] = str(hot_comment['likedCount'])
            # 评论时间
            comment_info['comment_date'] = time.localtime(int(str(hot_comment['time'])[:10]))
            comment_info['comment_date'] = time.strftime("%Y-%m-%d %H:%M:%S", comment_info['comment_date'])
            # 评论类型
            comment_info['comment_type'] = 'hot_comments'  # 标识热门评论还是普通评论
            # 评论分页
            comment_info['offset'] = page
            # 获取用户信息
            user_message = get_user(comment_info['user_id'])  # 外调函数
            # 用户年龄
            comment_info['user_age'] = str(user_message['age'])
            # 用户性别
            comment_info['user_gender'] = str(user_message['gender'])
            # 用户所在地区
            comment_info['user_province'] = str(user_message['province'])
            comment_info['user_city'] = str(user_message['city'])
            # 个人介绍
            comment_info['user_introduce'] = user_message['signature'].strip().replace('"', '').replace(',', '，')\
                .replace(u'\xa0', ' ').replace(u'\n', ' ').replace(u'\x00', ' ')
            # 注册时间
            comment_info['createTime'] = user_message['createTime']
            # 注册天数/云村村龄
            comment_info['createDays'] = user_message['createDays']
            # 用户等级
            comment_info['level'] = user_message['level']
            # 动态数
            comment_info['eventCount'] = user_message['eventCount']
            # 关注数
            comment_info['follows'] = user_message['follows']
            # 粉丝数
            comment_info['followeds'] = user_message['followeds']
            # 是否公开播放记录
            comment_info['ifOpenPlayRecord'] = user_message['peopleCanSeeMyPlayRecord']
            # 听歌累计数量
            comment_info['listenSongs'] = user_message['listenSongs']
            # 创建的歌单数量
            comment_info['playlistCount'] = user_message['playlistCount']
            # 歌单被订阅数次数
            comment_info['listBeStowCount'] = user_message['playlistBeSubscribedCount']
            # 用户头像
            comment_info['userAvatar'] = user_message['avatarUrl']
            # 用户vip类型
            comment_info['vipType'] = hot_comment['user']['userType']
            # 用户vip等级
            if hot_comment['user']['vipRights']:
                comment_info['redVipLevel'] = hot_comment['user']['vipRights']['redVipLevel']
            else:
                comment_info['redVipLevel'] = 0
            # 如果是回复别人的评论，则提取
            if hot_comment['beReplied']:
                for beR in hot_comment['beReplied']:
                    # 被回复id
                    comment_info['beRepliedCommentId'] = beR['beRepliedCommentId']
                    # 被回复内容
                    comment_info['beReplied_content'] = str(beR['content']).strip().replace('"', '')\
                        .replace(',', '，').replace(u'\xa0', ' ').replace(u'\n', ' ').replace(u'\x00', ' ')
                    # 被回复的id
                    comment_info['beR_userId'] = beR['user']['userId']
            else:
                comment_info['beRepliedCommentId'] = 0
                comment_info['beReplied_content'] = ' '
                comment_info['beR_userId'] = 0
            # 将提取的信息封装成一个数据list，传给save函数
            all_comments_list.append(comment_info)
            count_hot += 1
            print(f'热评{count_hot}  :', comment_info['likeCount'], comment_info['content'], '——By', comment_info['user_name'])
        """------------------------------------------最新评论---------------------------------------"""
        comments = result['comments']  # 获取普通评论
        count_normal = 0
        for comment in comments:
            comment_info = {}
            # 歌曲id
            comment_info['song_id'] = song_id
            # 歌曲评论总数
            comment_info['totalCount'] = result['total']
            # 用户ID
            comment_info['user_id'] = str(comment['user']['userId'])
            # 用户名
            comment_info['user_name'] = comment['user']['nickname'].replace(',', '，')\
                .replace('"', '').replace(u'\x00', ' ')
            # 评论内容
            comment_info['content'] = comment['content'].strip().replace('"', '').replace(',', '，')\
                .replace(u'\xa0', ' ').replace(u'\n', ' ').replace(u'\x00', ' ')
            # 评论ID
            comment_info['comment_id'] = str(comment['commentId'])
            # 评论点赞数
            comment_info['likeCount'] = str(comment['likedCount'])
            # 评论时间
            comment_info['comment_date'] = time.localtime(int(str(comment['time'])[:10]))
            comment_info['comment_date'] = time.strftime("%Y-%m-%d %H:%M:%S", comment_info['comment_date'])
            # 评论类型
            comment_info['comment_type'] = 'normal_comments'  # 标识热门评论还是普通评论
            # 评论分页
            comment_info['offset'] = page
            # 获取用户信息
            user_message = get_user(comment_info['user_id'])  # 外调函数
            # 用户年龄
            comment_info['user_age'] = str(user_message['age'])
            # 用户性别
            comment_info['user_gender'] = str(user_message['gender'])
            # 用户所在地区
            comment_info['user_province'] = str(user_message['province'])
            comment_info['user_city'] = str(user_message['city'])
            # 个人介绍
            comment_info['user_introduce'] = user_message['signature'].strip().replace('"', '').replace(',', '，')\
                .replace(u'\xa0', ' ').replace(u'\n', ' ').replace(u'\x00', ' ')
            # 注册时间
            comment_info['createTime'] = user_message['createTime']
            # 注册天数/云村村龄
            comment_info['createDays'] = user_message['createDays']
            # 用户等级
            comment_info['level'] = user_message['level']
            # 动态数
            comment_info['eventCount'] = user_message['eventCount']
            # 关注数
            comment_info['follows'] = user_message['follows']
            # 粉丝数
            comment_info['followeds'] = user_message['followeds']
            # 是否公开播放记录
            comment_info['ifOpenPlayRecord'] = user_message['peopleCanSeeMyPlayRecord']
            # 听歌累计数量
            comment_info['listenSongs'] = user_message['listenSongs']
            # 创建的歌单数量
            comment_info['playlistCount'] = user_message['playlistCount']
            # 歌单被订阅数次数
            comment_info['listBeStowCount'] = user_message['playlistBeSubscribedCount']
            # 用户头像
            comment_info['userAvatar'] = user_message['avatarUrl']
            # 用户vip类型
            comment_info['vipType'] = comment['user']['userType']
            # 用户vip等级
            if comment['user']['vipRights']:
                comment_info['redVipLevel'] = comment['user']['vipRights']['redVipLevel']
            else:
                comment_info['redVipLevel'] = 0
            # 如果是回复别人的评论，则提取
            if comment['beReplied']:
                for beR in comment['beReplied']:
                    # 被回复id
                    comment_info['beRepliedCommentId'] = beR['beRepliedCommentId']
                    # 被回复内容
                    if beR['content']:
                        comment_info['beReplied_content'] = beR['content'].strip().replace('"', '').replace(',', '，')\
                            .replace(u'\xa0', ' ').replace(u'\n', ' ').replace(u'\x00', ' ')
                    else:
                        comment_info['beReplied_content'] = ' '
                        # 被回复的id
                    comment_info['beR_userId'] = beR['user']['userId']
            else:
                comment_info['beRepliedCommentId'] = 0
                comment_info['beReplied_content'] = ' '
                comment_info['beR_userId'] = 0
            # 将提取的信息封装成一个数据list，传给save函数
            all_comments_list.append(comment_info)
            count_normal += 1
            # print(f'新评{count_normal}  :', comment_info['likeCount'], comment_info['content'], '——By', comment_info['user_name'])
        """------------------------------------------end---------------------------------------"""
    elif result['code'] == -460:
        print('您已触发反爬，可能无法继续根据api解析json数据！请想办法解决！或者用selenium爬取')
        exit()
    return all_comments_list


def get_user(user_id):
    """
    获取评论者信息
    """
    data = {}  # 以字典的方式存利于取，因为知道key即可对应value
    url = 'https://music.163.com/api/v1/user/detail/{id}'.format(id=user_id)
    response = requests.get(url=url, headers=get_header())
    # 将字符串转为json格式
    js = json.loads(response.text)
    if js['code'] == 200:
        # 注册时间
        if js['createTime'] <= 0:
            data['createTime'] = '已注销'
        else:
            data['createTime'] = time.localtime(int(str(js['createTime'])[:10]))
            data['createTime'] = time.strftime("%Y-%m-%d %H:%M:%S", data['createTime'])
        # 注册天数/云村 村龄
        data['createDays'] = js['createDays']
        # 用户id
        data['userId'] = user_id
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
        if js['profile']['signature']:
            data['signature'] = js['profile']['signature']  # 个人介绍
            data['signature'] = data['signature'].replace('"', '')
        else:
            data['signature'] = ' '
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
        # 用户头像
        data['avatarUrl'] = js['profile']['avatarUrl']  # 头像
    elif js['code'] == -460:
        print('您已触发反爬，可能无法继续根据api解析json数据！请想办法解决！或者用selenium爬取')
        exit()
    else:  # 可能用户注销了，找不到用户。
        # 注册时间
        data['createTime'] = ' '
        # 注册天数/云村 村龄
        data['createDays'] = '0'
        # 用户id
        data['userId'] = '0'
        # 用户名称
        data['nickname'] = ' '
        # 用户等级
        data['level'] = '0'
        # 性别
        data['gender'] = '未知'
        # 动态数
        data['eventCount'] = '0'
        # 关注数
        data['follows'] = '0'
        # 粉丝数
        data['followeds'] = '0'
        # 个人介绍
        data['signature'] = '无'
        # 城市
        data['province'] = '无'
        data['city'] = '无'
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
        # 用户头像
        data['avatarUrl'] = ' '
    # print(data)
    return data


def save_info(db_path, datalist):
    """
    保存歌曲详情
    :param db_path: 数据库路径
    :param data: 爬取到的歌曲信息
    :return: none
    """
    """--------------------------------------------start--------------------------------------------"""
    # # 表名
    table = "comments_info"
    to_text = {'user_name', 'content', 'comment_date', 'comment_type', 'createTime', 'user_gender',
               'user_introduce', 'user_province', 'user_city', 'userAvatar', 'beReplied_content'}
    """----------------------------------------------end-------------------------------------------"""
    # 以下是可复用代码
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    count_comments = 0
    for data in datalist:
        # 中文段数据需要加上双引号
        for text in to_text:  # 在内容前后加上"",才符合sql语句的规则
            data[text] = '"' + data[text] + '"'
        keys = ', '.join(data.keys())  # 列的字段
        values = ', '.join(['%s'] * len(data))  # 行字段'
        # 插入数据
        # print(data.values())
        sql = 'INSERT INTO {table}({keys}) VALUES ({values})'.format(table=table, keys=keys, values=values)
        # 将字段的value转化为元祖存入
        # print(sql % tuple(data.values()))
        cur.execute(sql % tuple(data.values()))
        count_comments += 1
    # 爬取一页存一页，执行完一页的sql语句再commit提交，避免出现存一半出错导致数据重复或缺失。
    conn.commit()
    cur.close()
    conn.close()
    print(f'本次累计存入{count_comments}条评论！ ↑  ↑  ↑ ')
    # print('成功！将1个歌单详情信息保存到数据库！')


def has_spider(db_path):
    # 查询comments_info表里已经爬了几首歌曲的首页评论，按照song_id分组
    table_name = 'comments_info'
    column_name = 'song_id'
    sql = 'select count({column}) from (select {column} from {table} group by {column})'.format(table=table_name,
                                                                                         column=column_name)
    # 以下是可复用代码
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    data = cur.execute(sql)
    a = 0
    for item in data:
        for i in item:
            a = int(i)
    cur.close()
    conn.close()
    return a


def get_comments_info(db_path, id_list):
    page = 0  # 目前只爬取热评，只爬第0页，需要多页的可以设置循环[起始，结束，步长]，加个评论type
    # 以下是可复用代码
    spider_count = has_spider(db_path)
    print('上次已爬取', spider_count, '首！')
    start_pointer = 0
    for the_id in id_list:
        time.sleep(random.randint(3, 5))
        start_pointer += 1  # 一爬取一页，累加1
        print('完成！正在爬取第', start_pointer, '首！', the_id, end=' ↓  ↓  ↓ \n')
        datalist = get_comments(the_id, page)  # 获取歌曲信息
        save_info(db_path, datalist)  # 保存歌曲信息


def read_song_id(db_path):
    """
    此函数从数据表playlist里读取author_id,
    以便后期快速访问各个歌单、创作者页面，爬取信息。
    :param db_path: 数据库位置
    :return sql_list: 返回歌单id，歌单url，作者id，作者url
    """
    """--------------------------------------------start--------------------------------------------"""
    # 每次需要读取一列id内容直接改这两个即可
    colm_name = 'song_id'
    table_name1 = 'songs'
    table_name2 = 'comments_info'
    time_span = 5  # 估算一个song_id需要多久，然后手动写这个数
    """---------------------------------------------end-----------------------------------------"""
    # 以下是可复用代码
    id_list = []  # 保存读取出的信息
    list_count = 0  # 累加器，记录读取的条数
    conn = sqlite3.connect(db_path)  # 连接数据库
    cur = conn.cursor()  # 获取操作数据库的游标
    # 创建数据库
    sql = '''select {colm_name} from (
                select {colm_name} from {table1} 
                    group by {colm_name})
             except 
             select {colm_name} from {table2} 
                 group by {colm_name};'''.format(colm_name=colm_name, table1=table_name1, table2=table_name2)
    sql_result = cur.execute(sql)  # 列表嵌套元组
    for item in sql_result:
        for url in item:
            id_list.append(url)  # 提取数据为一维，方便操作
            list_count += 1
    cur.close()
    conn.close()
    print('从表', table_name1, '中读取', colm_name, '成功！共', list_count, '条未爬取歌曲！')
    if not list_count:
        exit()
    pre_time = list_count * time_span  # 预算还要多久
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
    """----------------------------------------------start------------------------------------------"""
    # 创建表只需要更改这两个变量
    table_name = 'comments_info'
    colm_name = '''
        id          integer
        primary key autoincrement,
        song_id numeric,
        totalCount numeric,
        user_id numeric,
        user_name  text,
        comment_id numeric,
        content text,
        likeCount numeric,
        comment_date text,
        comment_type text,
        offset numeric,
        createTime text,
        createDays numeric,
        level numeric,
        user_age numeric,
        user_gender text,
        eventCount numeric,
        follows numeric,
        followeds numeric,
        user_introduce text,
        user_province text,
        user_city text,
        ifOpenPlayRecord numeric,
        listenSongs numeric,
        playlistCount numeric,
        listBeStowCount numeric,
        userAvatar  text,
        vipType numeric,
        redVipLevel numeric,
        beRepliedCommentId numeric,
        beReplied_content text,
        beR_userId numeric'''
    """----------------------------------------------end------------------------------------------"""
    # 以下是可复用代码
    conn = sqlite3.connect(path)  # 连接数据库
    c = conn.cursor()  # 获取操作数据库的游标
    sql = 'drop table if exists {name};'.format(name=table_name)
    c.execute(sql)  # 如果已存在表songs，删除
    sql = 'create table {name}({colm_name});'.format(name=table_name, colm_name=colm_name)
    c.execute(sql)  # 创建表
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
    get_comments_info(db_path, id_list)

    # 测试部分
    # get_comments_info(db_path, 1824025894, 0)  # 慢热的歌曲热评


# 程序入口，确保程序执行的流程
if __name__ == '__main__':  # 当程序被调用执行时, 按照此语句入口的顺序执行程序，不至于乱序调用
    # 执行主函数
    main()