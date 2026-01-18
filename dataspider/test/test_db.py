import datetime
import sqlite3
from pprint import pprint

from flask import Flask, render_template, request

db = '../../data/NEC_Music.db'


# def check_count(db_path, table_name, column_name):
#     """
#     首页需要显示数据量，用此函数查询数据库数据条目
#     :param db_path:数据库路径
#     :param table_name:要查询的表
#     :param column_name:要计数的列名(去重计算)
#     :return:计算得到的条数
#     """
#     sql = 'select count({column}) from (select * from {table} group by {column})'.format(table=table_name,
#                                                                                          column=column_name)
#     # 以下是可复用代码
#     conn = sqlite3.connect(db_path)
#     cur = conn.cursor()
#     data = cur.execute(sql)
#     count = 0
#     for item in data:
#         for i in item:
#             count = int(i)
#     cur.close()
#     conn.close()
#     return count
#
#
# def check_count_where(db_path, table_name, column_name, where):
#     """
#     首页需要显示数据量，用此函数查询数据库数据条目
#     :param where: 查询限定条件
#     :param db_path:数据库路径
#     :param table_name:要查询的表
#     :param column_name:要计数的列名(去重计算)
#     :return:计算得到的条数
#     """
#     sql = 'select count({column}) from (select * from {table} group by {column}) where {where}'.format(table=table_name,
#                                                                                                        column=column_name,
#                                                                                                        where=where)
#     # 以下是可复用代码
#     conn = sqlite3.connect(db_path)
#     cur = conn.cursor()
#     data = cur.execute(sql)
#     count = 0
#     for item in data:
#         for i in item:
#             count = int(i)
#     cur.close()
#     conn.close()
#     return count
#
#
# playlist_count = check_count(db, 'playlist', 'list_id')
# print(playlist_count)
# songs_count = check_count(db, 'songs', 'song_id')
# print(songs_count)
# comments_count = check_count(db, 'comments_info', 'comment_id')
# print(comments_count)
# hot_comments_count = check_count_where(db, 'comments_info', 'comment_id', 'comment_type = "hot_comments"')
# print(hot_comments_count)


"""测试用一个函数一次链接4次读取取出4个count"""
def get_count(db_path):
    """
    首页需要显示数据量，用此函数查询数据库数据条目
    :param db_path:数据库路径
    :param table_name:要查询的表
    :param column_name:要计数的列名(去重计算)
    :return:计算得到的条数
    """
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    # 读取歌单、歌曲、评论总数
    result_list = []
    table = ['playlist', 'songs', 'comments_info', 'comments_info']
    column = ['list_id', 'song_id', 'comment_id', 'comment_id']
    for index in range(0, 3):
        table_name = table[index]
        column_name = column[index]
        sql1 = 'select count({column}) from (select * from {table} group by {column})'.format(table=table_name,
                                                                                                     column=column_name)
        result = cur.execute(sql1)
        count = 0
        for r in result:
            for i in r:
                count = int(i)
        result_list.append(count)
    # 读取精彩评论条数
    table_name = table[3]
    column_name = column[3]
    where = 'comment_type = "hot_comments"'
    sql2 = 'select count({column}) from (select {column} from {table} where {where} group by {column})'.format(
        table=table_name,
        column=column_name,
        where=where)
    result = cur.execute(sql2)
    count = 0
    for r in result:
        for i in r:
            count = int(i)
    result_list.append(count)
    cur.close()
    conn.close()
    return result_list


data = get_count(db)
print(data)


"""测试data.keys()批量定义"""
# data = {}
# key_list =['list_img', 'list_url', 'list_name', 'list_tags', 'describe', 'built_time',  'star_count', 'share_count', 'song_count', 'play_count', 'avatarUrl', 'author_name', 'level', 'followeds', 'signature', 'province', 'city', 'age', 'listenSongs', 'playlistCount', 'playlistBeSubscribedCount']
# for key in key_list:
#     data[key] = ' '
# print(data)
# print(data.keys())
# # 中文段数据需要加上双引号
# for text in data.keys():  # 在内容前后加上"",才符合sql语句的规则
#     data[text] = '"' + data[text] + '"'
# keys = ', '.join(data.keys())  # 列的字段
# values = ', '.join(['%s'] * len(data))  # 行字段'
# print(keys)
# print(values % tuple(data.values()))


"""将数据库的数据读出来"""
# conn = sqlite3.connect('../../data/NEC_Music.db')
# cur = conn.cursor()
# data = {}
# datalist = []
# key_list = ['list_img', 'list_url', 'list_name', 'list_tags', 'describe', 'built_time', 'star_count', 'share_count',
#             'song_count', 'play_count', 'avatarUrl', 'author_name', 'level', 'followeds', 'signature', 'province',
#             'city', 'age', 'listenSongs', 'playlistCount', 'playlistBeSubscribedCount']
# for key in key_list:
#     data[key] = ' '
# # keys = ', '.join(data.keys())  # 列的字段
# keys = ', '.join(key_list)  # 列的字段
# sql = 'select {keys} from playlist_info inner join author_info where userId = author_id group by list_id'.format(keys=keys)
# result = cur.execute(sql)
# for row in result:
#     # print(type(row), row) # 可以见到每一行内容放在一个元组里
#     data = {}  # 如果不清空，字典已存在的key是无法覆盖的
#     for index in range(len(row)):
#         data[key_list[index]] = row[index]
#     # print(data)
#     datalist.append(data)
# # print(datalist)
# for d in datalist:
#     print(d)
# cur.close()
# conn.close()
# # pprint(datalist)
