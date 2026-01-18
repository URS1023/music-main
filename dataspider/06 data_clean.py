import random
import sqlite3
import json
import time
import re
import requests

"""数据二次清洗模块，方便数据可视化使用"""


def get_tags_describe():
    # 读取数据
    datalist = []
    conn = sqlite3.connect('../data/NEC_Music.db')
    cur = conn.cursor()
    sql = 'select list_id, list_tags, describe from playlist_info'
    result = cur.execute(sql)
    print('result:')
    # 清洗
    for row in result:
        data = {}
        data['list_id'] = row[0]
        data['list_tags'] = row[1].replace('/',' ')
        data['describe'] = row[2].replace(u'介绍：\n' ,'').replace('/',' ')
        datalist.append(data)
        print(data)
    return datalist


def update_tags_describe(datalist):
    # 连接数据库
    conn = sqlite3.connect('../data/NEC_Music.db')
    cur = conn.cursor()
    # 给字符串加双引号
    to_string = {'list_tags', 'describe'}  # 需要加双引号的key
    # 更新数据
    for data in datalist:
        for key in to_string:
            data[key] = '"' + data[key] + '"'
            sql = 'update playlist_info set {key}={value} where list_id={id}'.format(key=key,value=data[key],id=data['list_id'])
            cur.execute(sql)  # 将字段的value转化为元祖存入
    conn.commit()
    cur.close()
    conn.close()


def clean_tags_describe():
    """playlist_info中标签含有"/","介绍：\n"，需要清洗"""
    datalist = get_tags_describe()
    update_tags_describe(datalist)
    print("清洗tags、describe完成！请查看数据库")


def clean_city():  # 暂时没找全城市编码，等后面有空再实现
    """author_info和comments_info的城市转换"""
    pass


def clean_gender():
    # 连接数据库
    conn = sqlite3.connect('../data/NEC_Music.db')
    cur = conn.cursor()
    sql = 'update author_info set gender="隐藏" where gender="0"'
    cur.execute(sql)
    sql = 'update comments_info set gender="隐藏" where gender="0"'
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    print('author、comments_info的性别清洗完成！')


def clean_song_lyric():
    """清洗歌词里面的\n符号，另存新表，保证song_id存在，方便存取"""
    pass


if __name__ == '__main__':
    # 清洗tag和describe
    # clean_tags_describe()
    # 收听记录公开与否（True or False）to （公开 or 隐藏）（直接在路由清洗即可）
    # author、comments两个表，性别gender == 0，清洗成(隐藏)
    # clean_gender()
    # 地点清洗
    # 歌词清洗(存入新表，可以用来生成词云图)songs_info
    clean_song_lyric()
    # 评论清洗

