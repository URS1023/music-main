# 引入所需模块
import time
import random  # 模拟人类停歇操作
from selenium import webdriver  # 浏览器驱动对象，负责获取元素、操作元素、
import sqlite3  # 操作数据库，读取数据

"""
此模块调用playlist存在数据库的url，访问所有的歌单拥有者详情页，爬取歌单拥有者的内容
"""


def save_track_info(path, datalist2):
    """
    在歌单详情页，保存对于歌单的歌曲url信息。
    :param path: 数据库路径
    :param datalist2:
    :return:
    """
    # 插入数据
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    for data in datalist2:  # datalist是二重列表,列表中嵌套列表
        for index in range(len(data)):  # 操作子列表
            if index == 1 or index == 4:  # 这两个index所在的位置存的是数值内容,所以不需要加""
                continue  # 因为有id自动生成,所以index因该是1,5
            data[index] = '"' + data[index] + '"'  # 在内容前后加上"",才符合sql语句的规则
        sql = '''
        insert into songs(list_href, list_id, list_name, song_url, song_id, song_title, song_duration, artist_name, album) VALUES (%s)''' % ",".join(data)
        # print(sql)
        cur.execute(sql)
        conn.commit()
    cur.close()
    conn.close()
    # print('成功！将歌单里的10个歌曲url信息保存到数据库！')


def save_list_info(path, datalist1):
    """
    在歌单详情页，将爬取到的歌单信息保存到数据库
    :param path: 数据库路径
    :param datalist1: 歌单详情页信息
    :return: none
    """
    # 插入数据
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    for data in datalist1:  # datalist是二重列表,列表中嵌套列表
        for index in range(len(data)):  # 操作子列表
            if index == 1 or index == 5 or index == 8 or index == 9:  # 这两个index所在的位置存的是数值内容,所以不需要加""
                continue  # 因为有id自动生成,所以index因该是1,5
            elif index == 10 or index == 14 or index == 15:  # 这两个index所在的位置存的是数值内容,所以不需要加""
                continue  # 因为有id自动生成,所以index因该是1,5
            data[index] = '"' + data[index] + '"'  # 在内容前后加上"",才符合sql语句的规则
        sql = '''
        insert into playlist_info(list_url, list_id, list_name, list_img, author_url, author_id, author_name, built_time, star_count, share_count, comment_count, list_tags, describe, song_count, play_count)
        VALUES (%s)''' % ",".join(data)
        # print(sql)
        cur.execute(sql)
        conn.commit()
    cur.close()
    conn.close()
    # print('成功！将1个歌单详情信息保存到数据库！')


def has_page(db_path):
    """
    计算已爬取的页数，从上次出错的页面开始爬起
    :param db_path: 数据库路径
    :return: 返回已爬页数
    """
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    sql = 'select count(id) from playlist_info'
    data = cur.execute(sql)
    a = 0
    b = 0
    for item in data:
        for i in item:
            a = i
    sql = 'select count(id) from songs'
    data = cur.execute(sql)
    for item in data:
        for i in item:
            b = i
    cur.close()
    conn.close()
    if b == a * 10:
        print('上次爬取完整，正在从新的一页开始爬取！')
        return a
    else:
        print('上次爬取不完整，请修改bug，且清理多余的内容')
        exit()


def get_playlist_info(db_path, sql_list_url):
    """
    get_info其中一个模块，负责调用url，爬取歌单详情页的歌单、歌曲信息
    :param sql_list_url: 数据表playlist的歌单url
    :param db_path: 数据库位置
    :return: none
    """
    browser = webdriver.Chrome('../chromedriver.exe')  # 配置浏览器
    url_count = 0  # 累加器，记录着爬取歌单详情页的进度
    start_page = has_page(db_path)
    for sql_url in sql_list_url:
        # browser.set_window_size(1200, 700)
        # 保存歌单列表的内容
        if url_count < start_page:  # 如果爬取出错，在上次爬取的地方继续开始
            url_count += 1    # 如已爬取8页，就设置count<8，这样每次重来都不需要重新爬取
            continue      # 但是需要将init()注释掉
        datalist_all = []
        datalist = []  # 存储歌单列表页面的所有item的url
        # 根据所获取的url捕获一个歌单详情
        browser.implicitly_wait(10)  # 隐式等待，找不到DOM节点，等待10秒再找一次
        browser.get(sql_url)
        time.sleep(random.randint(5, 8))  # 模拟人类操作，随机停顿等待加载完成
        iframe = browser.find_element_by_class_name('g-iframe')
        iframe.send_keys(u'ue010')  # 下拉到页面低端，方便看到下一页按钮
        browser.switch_to.frame(iframe)  # 切换到iframe里面
        time.sleep(random.randint(4, 5))
        # 定位歌单详情内容容器
        item = browser.find_element_by_xpath('//*[@class="m-info f-cb"]')

        list_url = sql_url
        datalist.append(list_url)

        list_id = list_url.replace('https://music.163.com/playlist?id=', '')
        datalist.append(list_id)

        list_title = item.find_element_by_xpath('./div[2]/div/div[1]/div/h2').text
        datalist.append(list_title)

        list_img = item.find_element_by_xpath('./div[1]/img').get_attribute('src')
        datalist.append(list_img)

        author_url = item.find_element_by_xpath('./div[2]/div/div[2]/span[1]/a').get_attribute('href')
        datalist.append(author_url)

        author_id = author_url.replace('https://music.163.com/user/home?id=', '')  # 提取歌单author的id
        datalist.append(author_id)  # 保存歌单创建者id

        author_name = item.find_element_by_xpath('./div[2]/div/div[2]/span[1]/a').text
        datalist.append(author_name)

        built_time = item.find_element_by_xpath('./div[2]/div/div[2]/span[2]').text.replace(' 创建', '')
        datalist.append(built_time)

        star_count = item.find_element_by_xpath('//*[@id="content-operation"]/a[3]/i').text
        star_count = star_count.replace('万', '0000')
        star_count = star_count.replace('(', '')
        star_count = star_count.replace(')', '')
        star_count = star_count.replace('收藏', '0')
        datalist.append(star_count)

        share_count = item.find_element_by_xpath('//*[@id="content-operation"]/a[4]/i').text
        share_count = share_count.replace('万', '0000')
        share_count = share_count.replace('(', '')
        share_count = share_count.replace(')', '')
        share_count = share_count.replace('分享', '0')
        datalist.append(share_count)

        comment_count = item.find_element_by_xpath('//*[@id="content-operation"]/a[6]/i').text
        comment_count = comment_count.replace('万', '0000')
        comment_count = comment_count.replace('(', '')
        comment_count = comment_count.replace(')', '')
        comment_count = comment_count.replace('评论', '0')
        datalist.append(comment_count)

        list_tag = ''
        list_tags = item.find_elements_by_xpath('./div[2]/div/div[4]/a')
        for tag in list_tags:
            list_tag += tag.text + ' '
        datalist.append(list_tag)

        describe = item.find_element_by_xpath('//*[@id="album-desc-more"]').get_attribute('textContent')
        describe = describe.replace('"', '')
        describe = describe.replace('\'', '')
        datalist.append(describe)

        song_count = item.find_element_by_xpath('//*[@id="playlist-track-count"]').text
        datalist.append(song_count)

        play_count = item.find_element_by_xpath('//*[@id="play-count"]').text
        datalist.append(play_count)

        # print(datalist)
        datalist_all.append(datalist)
        save_list_info(db_path, datalist_all)  # 读一页存一页
        # try:
        #     save_list_info(db_path, datalist_all)  # 读一页存一页
        # except Exception as e:
        #     print(e, '\n该页歌单详情存数据库时出错！\n', datalist_all)

        # 提取歌单前十首歌曲的信息
        item = browser.find_elements_by_xpath('//div[@class="j-flag"]/table/tbody/tr')  # 定位元素盒子位置
        track_song_data = []  # 用来存一个歌单的10首歌曲的信息

        for ite in item:
            song_data = []  # 用来临时存单首歌曲的信息
            # 先保存歌单di等内容
            song_data.append(list_url)
            song_data.append(list_id)
            song_data.append(list_title)

            song_url = ite.find_element_by_xpath('./td[2]/div/div/div/span/a').get_attribute('href')
            song_data.append(song_url)

            song_id = song_url.replace('https://music.163.com/song?id=', '')
            song_data.append(song_id)

            song_title = ite.find_element_by_xpath('./td[2]/div/div/div/span/a/b').get_attribute('title')
            song_title = song_title.replace('"', '')
            song_title = song_title.replace('\'', '')
            song_data.append(song_title)

            song_duration = ite.find_element_by_xpath('./td[3]/span').text
            song_duration.replace(':', '分')
            song_data.append(song_duration)

            artist_name = ite.find_element_by_xpath('./td[4]/div').get_attribute('title')
            artist_name = artist_name.replace('"', '')
            artist_name = artist_name.replace('\'', '')
            song_data.append(artist_name)

            album_name = ite.find_element_by_xpath('./td[5]/div/a').get_attribute('title')
            album_name = album_name.replace('"', '')
            album_name = album_name.replace('\'', '')
            song_data.append(album_name)

            # print(song_data)
            track_song_data.append(song_data)
        # try:
        #     save_track_info(db_path, track_song_data)  # 读一首存一首
        # except Exception as e:
        #     print(e, '\n该页歌单的歌曲信息存数据库时出错！\n', datalist_all)
        save_track_info(db_path, track_song_data)  # 读一首存一首
        url_count += 1  # 一爬取一页，累加1
        print('完成！共', len(sql_list_url), '页！已爬取', url_count, '页！')
    browser.close()


def read_playlist_url(db_path):
    """
    get_playlist_info()调用此函数从数据表playlist里读取url
    以便后期快速访问各个歌单、创作者页面，爬取信息。
    :param db_path: 数据库位置
    :return sql_list: 返回歌单id，歌单url，作者id，作者url
    """
    sql_list = []  # 保存读取出的信息
    list_count = 0  # 累加器，记录读取的条数
    conn = sqlite3.connect(db_path)  # 连接数据库
    cur = conn.cursor()  # 获取操作数据库的游标
    # 创建数据库
    sql = "select list_url from playlist"
    sql_result = cur.execute(sql)  # 列表嵌套元组
    for item in sql_result:
        for url in item:
            sql_list.append(url)  # 提取数据为一维，方便操作
            list_count += 1
    cur.close()
    conn.close()
    print('读取歌单url成功！共', list_count, '条数据！')
    return sql_list


# 初始化数据库,创建数据库
def init_db(path):
    """
    被main直接调用，在爬取信息之前，调用此函数创建数据表table
    :param path: 数据库位置
    :return: none
    """
    conn = sqlite3.connect(path)  # 连接数据库
    c = conn.cursor()  # 获取操作数据库的游标
    sql = '''drop table if exists playlist_info;'''
    c.execute(sql)  # 如果已存在表playlist_info,删除
    sql = '''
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
    c.execute(sql)  # 创建表playlist_info
    sql = '''drop table if exists songs;'''
    c.execute(sql)  # 如果已存在表songs，删除
    sql = '''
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
    artist_name text,
    album_name text
    );'''
    c.execute(sql)  # 创建表songs
    conn.commit()
    conn.close()
    print('创建/初始化数据库表成功！')


def main():  # 整体工作流程
    """
    所有操作流程，按照此函数指定的顺序执行
    :return: none
    """
    # 初始化数据库
    db_path = '../data/NEC_Music.db'
    # init_db(db_path)
    # 打开数据库，读取url
    list_url = read_playlist_url(db_path)
    # 根据url获取所有歌单的详情
    get_playlist_info(db_path, list_url)


# 程序入口，确保程序执行的流程
if __name__ == '__main__':  # 当程序被调用执行时, 按照此语句入口的顺序执行程序，不至于乱序调用
    # 调用函数
    main()


