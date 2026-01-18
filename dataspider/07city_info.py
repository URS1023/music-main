# 引入所需模块
import time
import random  # 模拟人类停歇操作
from selenium import webdriver  # 浏览器驱动对象，负责获取元素、操作元素、
import sqlite3  # 操作数据库，读取数据
import random
import sqlite3
import json
import time
import re
import requests

"""
此模块负责爬取简述文章里，城市编码信息，存入数据库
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


browser = webdriver.Chrome('chromedriver.exe')
url = 'https://www.jianshu.com/p/c755e44e7780'
browser.get(url)
div = browser.find_element_by_xpath('//*[@id="__next"]/div[1]/div/div[1]/section[1]/article/p')
# p都在div里面，准备批量循环爬取
# for p in div:
#     data = {}
#
#     print(p.text)
datalist = []
for p in div:
    i = 1
    data = []
    data = div[i].text
    print(data)
    datalist.append(data)
    i += 1