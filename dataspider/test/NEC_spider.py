# 引入所需模块
import time
import random  # 模拟人类停歇操作
from selenium import webdriver  # 浏览器驱动对象，负责获取元素、操作元素、
from selenium.webdriver.common.by import By
import os  # 操作系统，删除数据库文件
import sqlite3  # 操作数据库，读取数据


# 获取所有歌单的url
def get_playlist_url(db_path):
    browser = webdriver.Chrome('../chromedriver.exe')  # 配置浏览器
    page_one_url = 'https://music.163.com/#/discover/playlist/?order=hot&cat=全部&limit=35&offset=0'  # 歌单列表首页
    datalist = []  # 存储歌单列表页面的所有item的url
    # 遍历所有歌单浏览页1-38页
    next_page_url = page_one_url  # 传入首页url
    page_count = 1  # 统计已爬取的页数，方便开发人员查看进度
    list_count = 0  # 统计已爬取的歌单数量，方便查看进度
    while next_page_url != 'javascript:void(0)':
        browser.get(next_page_url)  # 访问歌单首分页/下一分页的url
        time.sleep(random.randint(8, 12))  # 模拟人类操作，随机停顿等待加载完成
        iframe = browser.find_element_by_class_name('g-iframe')
        iframe.send_keys(u'ue010')  # 下拉到页面低端，方便看到下一页按钮
        browser.switch_to.frame(iframe)  # 切换到iframe里面
        # 计算页数
        pages = browser.find_elements_by_xpath('//*[@id="m-pl-pager"]/div/a')[-2].text
        # 获取下一页的url
        next_page_url = browser.find_element_by_xpath('//*[@id="m-pl-pager"]/div/a[11]').get_attribute('href')
        # 定位所需的提取内容的所有容器（循环要用）
        item_all = browser.find_elements_by_xpath('//ul[@id="m-pl-container"]/li')  # 获取所有歌单li元素
        # 获取歌单列表页面的信息
        for item in item_all:
            data = []

            list_url = item.find_element_by_xpath('./p[@class="dec"]/a').get_attribute('href')  # 获取每个歌单详情的url
            data.append(list_url)  # 爬取歌单详情的url，方便后期查找歌单详情的数据

            list_id = list_url.replace('https://music.163.com/playlist?id=', '')  # 歌单id
            # list_id = int(list_id)
            data.append(list_id)  # 保存歌单id

            list_name = item.find_element_by_xpath('./p[@class="dec"]/a').get_attribute('title')  # 获取歌单名
            data.append(list_name) # 保存歌单名

            list_img = item.find_element_by_xpath('./div/img').get_attribute('src')  # 获取歌单封面
            data.append(list_img)  # 保存封面

            author_url = item.find_element_by_xpath('./p[2]/a').get_attribute('href')  # 获取歌单创建人url
            data.append(author_url)  # 保存歌单创建者url

            author_id = author_url.replace('https://music.163.com/user/home?id=', '')  # 提取歌单author的id
            # author_id = int(author_id)
            data.append(author_id)  # 保存歌单创建者id

            author_name = item.find_element_by_xpath('./p[2]/a').get_attribute('title')  # 获取歌单创建人名称
            data.append(author_name)

            visit_count = item.find_element_by_xpath('./div/div/span[2]').text  # 获取歌单创建人名称
            visit_count = visit_count.replace('万', '0000')
            data.append(visit_count)

            list_count += 1  # 至此爬取完一个歌单，累加1
            datalist.append(data)  # 保存一个歌单的概要信息
            print(data)
        save_playlist_url(datalist, db_path)  # 取一页存一页，降低资源占用率
        datalist.clear()  # 清楚占用资源
        print('完成！共' + pages + '页！已爬取', page_count, '页，含有', list_count, '个歌单信息！')
        page_count += 1  # 累加器
    print('完成！已爬取所有分页歌单的基础信息')
    browser.close()
    return datalist


def save_playlist_url(datalist, db_path):
    # 插入数据
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    for data in datalist:  # datalist是二重列表,列表中嵌套列表
        for index in range(len(data)):  # 操作子列表
            if index == 1 or index == 5 or index == 7:  # 这两个index所在的位置存的是数值内容,所以不需要加""
                continue  # 因为有id自动生成,所以index因该是4,5
            data[index] = '"' + data[index] + '"'  # 在内容前后加上"",才符合sql语句的规则
        sql = '''insert into playlist(list_url,list_id,list_name,list_img,author_url, author_id,author_name,visit_count) VALUES (%s)''' % ",".join(data)
        cur.execute(sql)
        conn.commit()
    cur.close()
    conn.close()
    print('成功！将歌单信息保存到数据库！')


# 初始化数据库,创建数据库
def init_db(path):
    # os.remove(path)  # 数据库已经存在，则删除【不应该轻易删除，应该删除table优先】
    conn = sqlite3.connect(path)  # 连接数据库
    c = conn.cursor()  # 获取操作数据库的游标
    sql = '''
drop table if exists playlist_info;
create table playlist_info(
id integer primary key autoincrement,
list_url text,
list_id numeric,
list_name text,
list_img text,
author_url text,
author_id numeric,
author_name text,
built_time text,
star_count  numeric,
share_count numeric,
comment_count numeric,
list_tags text,
describe text,
song_count numeric,
play_count numeric );'''
    c.execute(sql)  #
    sql = '''
drop table if exists songs;
create table songs(
id          integer
    primary key autoincrement,
list_url text,
list_id numeric,
list_name text,
song_url text,
song_id numeric,
song_title text,
song_duration numeric,
artist_url text,
artist_id numeric,
artist_name text,
album_url text,
album_id numeric,
album_name text
);'''
    c.execute(sql)  #
    conn.commit()
    conn.close()
    print('创建/初始化数据库表成功！')


def get_playlist_info(db_path):
    pass


def main():  # 整体工作流程
    # 初始化数据库
    db_path = '../../data/NEC_Music.db'
    init_db(db_path)
    # 获取热门歌单，同时保存数据库
    get_playlist_url(db_path)  # 里面调用save_playlist_url()
    # 根据url获取所有歌单的详情
    get_playlist_info(db_path)
    # 详情里获取所有歌曲url和id

    # 根据歌曲id获取json


# 程序入口，确保程序执行的流程
if __name__ == '__main__':  # 当程序被调用执行时, 按照此语句入口的顺序执行程序，不至于乱序调用
    # 调用函数
    main()