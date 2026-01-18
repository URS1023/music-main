# 引入所需模块
import re
import urllib
import time
import json
import urllib.request
import random
from selenium.webdriver.common.by import By

from selenium import webdriver  # 浏览器驱动对象，负责获取元素、操作元素、
from selenium.webdriver.common.action_chains import ActionChains

browser = webdriver.Chrome('../chromedriver.exe')  # 配置浏览器
playlist_url = 'https://music.163.com/#/song?id=1383876932'  # 歌单列表首页
# browser.set_window_size(1200, 700)
playlist_info = []

browser.get(playlist_url)
time.sleep(5)
iframe = browser.find_element_by_class_name('g-iframe')
browser.switch_to.frame(iframe)

# 定位到换页位置

# 获取当前评论页数
pages = browser.find_elements_by_xpath('//*[@class="m-cmmt"]/div[3]/div/a')[-2].text
print('共有', pages, '页')
for p in range(0, int(pages) - 1):
    # 点击下一页评论
    next_button = browser.find_elements(By.XPATH, "//div[@class='m-cmmt']/div[3]/div[1]/a")[-1]
    next_button.send_keys(u'ue010')
    if next_button.text == '下一页':
        next_button.click()
    time.sleep(random.randint(8, 12))
# r = browser.page_source
# print(r)

browser.close()