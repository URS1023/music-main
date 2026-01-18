# 引入所需模块
import os
import re
from pprint import pprint

from selenium import webdriver  # 浏览器驱动对象，负责获取元素、操作元素、
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time


browser = webdriver.Chrome('../chromedriver.exe')  # 配置浏览器
playlist_url = 'https://music.163.com/#/playlist?id=5355729394'  # 歌单列表首页
# browser.set_window_size(1200, 700)
playlist_info = []

browser.get(playlist_url)
browser.switch_to.frame('g_iframe')
# 提取歌单详情内容

# 定位歌单详情内容容器
item = browser.find_element_by_xpath('//*[@class="m-info f-cb"]')

# 找出容器内需要的内容
list_id = playlist_url.replace('https://music.163.com/#/playlist?id=', '')
playlist_info.append(list_id)

list_title = item.find_element_by_xpath('./div[2]/div/div[1]/div/h2').text
playlist_info.append(list_title)

author_url = item.find_element_by_xpath('./div[2]/div/div[2]/span[1]/a').get_attribute('href')
playlist_info.append(author_url)

author_id = author_url.replace('https://music.163.com/user/home?id=', '')
playlist_info.append(author_id)

author_name = item.find_element_by_xpath('./div[2]/div/div[2]/span[1]/a').text
playlist_info.append(author_name)

built_time = item.find_element_by_xpath('./div[2]/div/div[2]/span[2]').text
playlist_info.append(built_time)

star_count = item.find_element_by_xpath('//*[@id="content-operation"]/a[3]/i').text
star_count.replace('(', '')
star_count.replace(')', '')
playlist_info.append(star_count)

share_count = item.find_element_by_xpath('//*[@id="content-operation"]/a[4]/i').text
share_count.replace('(', '')
share_count.replace(')', '')
playlist_info.append(share_count)

comment_count = item.find_element_by_xpath('//*[@id="cnt_comment_count"]').text
playlist_info.append(comment_count)

list_tag = ''
list_tags = item.find_elements_by_xpath('./div[2]/div/div[4]/a')
for tag in list_tags:
    list_tag += tag.text + ' '
playlist_info.append(list_tag)

# describe_raw = item.find_element_by_xpath('//*[@id="album-desc-more"]')
# print(describe_raw)
# describe = describe_raw.find_element_by_xpath('string(.)').extract()[0]
# playlist_info.append(describe)


# 获取结束
print(playlist_info)
print('歌单详情页内容获取结束')
browser.close()