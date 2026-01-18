# 引入所需模块
from pprint import pprint

from selenium import webdriver  # 浏览器驱动对象，负责获取元素、操作元素、
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time


browser = webdriver.Chrome('../chromedriver.exe')  # 配置浏览器
song_page = 'https://music.163.com/#/song?id=190072'
# 遍历所有歌单浏览页1-38页
browser.get(song_page)  # 访问网易云音乐主页
browser.switch_to.frame('g_iframe')  # 切换到iframe里面
# 进入一个歌单里寻找歌单信息
comments = []
comment_item = browser.find_elements_by_xpath('//div[@class="cmmts j-flag"]/div')  # 进入评论区div
print(type(comment_item), comment_item)
# 遍历所有评论
for com in comment_item:
    comment = com.find_element_by_xpath('./div[@class="cntwrap"]/div[1]/div/a').text
    print(type(comment), comment)
    comments.append(comment)
print(comments)

# 正常获取评论内容
browser.close()
