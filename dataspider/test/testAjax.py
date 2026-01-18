# 尝试以json的方式，解析网易云评论和歌曲信息
import json
import sqlite3
import time
from pprint import pprint
import random

import requests

# 开局伪装浏览器
headers = {
        'Host': 'music.163.com',
        'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/63.0.3239.132 Safari/537.36'
}


def get_comments(song_id, page):
    """
    获取评论信息
    """
    url = 'http://music.163.com/api/v1/resource/comments/R_SO_4_{ID}?limit=20&offset={page}'.format(ID=song_id, page=page)
    response = requests.get(url=url, headers=headers)
    hot_comments_list = []
    comment_info = {}
    # 随机停顿
    time.sleep(random.randint(3, 4))
    # 将字符串转为json格式
    result = json.loads(response.text)
    if result['code'] == 200:
        hot_comments = result['hotComments']
        for hot_comment in hot_comments:
            # 歌曲id
            comment_info['song_id'] = song_id
            # 歌曲评论总数
            comment_info['totalCount'] = result['total']
            # 用户ID
            comment_info['user_id'] = str(hot_comment['user']['userId'])
            # 用户名
            comment_info['user_name'] = hot_comment['user']['nickname'].replace(',', '，').replace('"', '')
            # 评论内容
            comment_info['content'] = hot_comment['content'].strip().replace('"', '').replace(',', '，').replace(u'\xa0', ' ')
            # 评论ID
            comment_info['comment_id'] = str(hot_comment['commentId'])
            # 评论点赞数
            comment_info['likeCount'] = str(hot_comment['likedCount'])
            # 评论时间
            comment_info['date'] = time.localtime(int(str(hot_comment['time'])[:10]))
            comment_info['date'] = time.strftime("%Y-%m-%d %H:%M:%S", comment_info['date'])

            # 获取用户信息
            user_message = get_user(comment_info['user_id'])  # 外调函数
            # 用户年龄
            comment_info['user_age'] = str(user_message['age'])
            # 用户性别
            comment_info['user_gender'] = str(user_message['gender'])
            # 用户所在地区
            comment_info['user_city'] = str(user_message['city'])
            # 个人介绍
            comment_info['user_introduce'] = user_message['signature'].strip().replace('"', '').replace(',', '，').replace(u'\xa0', ' ')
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
            comment_info['OpenPlayRecord'] = user_message['peopleCanSeeMyPlayRecord']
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
                comment_info['redVipLevel'] = ' '
            # 如果是回复别人的评论，则提取
            if hot_comment['beReplied']:
                for beR in hot_comment['beReplied']:
                    # 被回复id
                    comment_info['beRepliedCommentId'] = beR['beRepliedCommentId']
                    # 被回复内容
                    comment_info['beReplied_content'] = beR['content'].strip().replace('"', '').replace(',', '，').replace(u'\xa0', ' ')
                    # 被回复的id
                    comment_info['beR_userId'] = beR['user']['userId']
            else:
                comment_info['beRepliedCommentId'] = ' '
                comment_info['beReplied_content'] = ' '
                comment_info['beR_userId'] = ' '
            # 将提取的信息封装成一个数据list，传给save函数
            hot_comments_list.append(comment_info)
            print(comment_info['level'],comment_info['vipType'], comment_info['redVipLevel'],comment_info['createTime'])
    elif result['code'] == -460:
        print('您已触发反爬，可能无法继续根据api解析json数据！请想办法解决！或者用selenium爬取')
        exit()
    # conn = sqlite3.connect('../../data/NEC_Music.db')
    # cur = conn.cursor()
    # sql = ''


def get_user(user_id):
    """
    获取评论者信息
    """
    data = {}  # 以字典的方式存利于取，因为知道key即可对应value
    url = 'https://music.163.com/api/v1/user/detail/{id}'.format(id=user_id)
    response = requests.get(url=url, headers=headers)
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
            data['gender'] = js['profile']['gender']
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


def main():
    # 前500页
    # for i in range(210000, 230000, 20):
    # 后500页
    # for i in range(0, 25000, 20):
    #     print('---------------第 ' + str(i // 20 + 1) + ' 页---------------')
    #     get_comments(i)

    # 测试：爬取一首个的热门评论
    get_comments(1824025894, 0)  # 获取慢热的评论

if __name__ == '__main__':
    main()