from datetime import timedelta  # 本来是用做时间转换的
import sqlite3  # 连接数据库
from matplotlib import pyplot as plt  # 负责绘图的模块
import jieba  # 提供分词、识词过滤模块
from wordcloud import WordCloud  # 词云，形成有遮罩效果的图形
from PIL import Image  # 图像处理，如图形虚化、验证码、图片后期处理等
import numpy as np  # 矩阵运算，中文显示需要运算空间


# 准备词云所需的文字
def refresh_all_lyric_word():
    conn = sqlite3.connect('../../data/NEC_Music.db')
    cur = conn.cursor()
    sql = '''select lyric from songs_info
          inner join playlist_info
          inner join songs
          on songs.song_id = songs_info.song_id and songs.list_id = playlist_info.list_id
          where list_tags like '%华语%' or list_tags like '%粤语%' group by songs.song_id'''
    text = ""
    table = cur.execute(sql)
    for lyric in table:
        text += lyric[0]
    cur.close()
    conn.close()
    print('已读取完所有歌词！准备分词')
    # jieba库将词拆分出来
    text = text.replace('制作人', '').replace('作词', '').replace('编曲', '').replace('作曲', '').replace('和声', '').replace('演唱', '')
    text = text.replace('他', '').replace('我', '').replace('你', '').replace('的', '').replace('啦', '').replace('了', '')
    text = text.replace('们', '').replace(' ', '').replace('她','').replace('这', '').replace('把', '').replace('啊','').replace('是','')
    lyric_cut = jieba.cut(text)
    lyric_str = ' '.join(lyric_cut)  # 分词拼接
    word_frequency = len(lyric_str)  # 计算分词数量/词频
    img = Image.open('../../static/img/wordcloud/backgroud/bg_lyric.jpg')  # 打开遮罩图片
    img_array = np.array(img)  # 将图片转换为色块数组，进行计算
    wc = WordCloud(
        background_color='white',
        mask=img_array,
        font_path='msyh.ttc'
    )
    wc.generate_from_text(lyric_str)
    print(f'分词{word_frequency}完毕！准备绘制图片！')
    # 更新词频统计
    conn = sqlite3.connect('../../data/NEC_Music.db')
    cur = conn.cursor()
    sql = '''update count_all set all_lyric_rate = {word_rate}'''.format(word_rate=word_frequency)
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    print('已更新词频')
    # 绘制图片
    fig = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')
    # 保存图片
    plt.savefig('../../static/img/wordcloud/all_lyric_word_'+ str(word_frequency)+'.jpg', dpi=500)
    print('图片已生成！请查看文件')
    img_url = '../../static/img/wordcloud/all_lyric_word_'+ str(word_frequency)+'.jpg'


def refresh_hot_com_word():
    conn = sqlite3.connect('../../data/NEC_Music.db')
    cur = conn.cursor()
    sql = '''select content from comments_info
              where comment_type = 'hot_comments' group by song_id'''
    text = ""
    table = cur.execute(sql)
    for lyric in table:
        text += lyric[0]
    print('已读取完所有热评！准备分词')
    # jieba库将词拆分出来                                                                                          '')
    text = text.replace('他', '').replace('我', '').replace('你', '').replace('的', '').replace('啦', '').replace('了', '')
    text = text.replace('们', '').replace(' ', '').replace('她', '').replace('这', '').replace('把', '').replace('啊', '').replace('是','')
    lyric_cut = jieba.cut(text)
    lyric_str = ' '.join(lyric_cut)  # 分词拼接
    word_frequency = len(lyric_str)  # 计算分词数量/词频
    img = Image.open('../../static/img/wordcloud/backgroud/bg_diy.jpg')  # 打开遮罩图片
    img_array = np.array(img)  # 将图片转换为色块数组，进行计算
    wc = WordCloud(
        background_color='white',
        mask=img_array,
        font_path='msyh.ttc'
    )
    wc.generate_from_text(lyric_str)
    print(f'分词{word_frequency}完毕！准备绘制图片！')
    # 更新词频统计
    sql = '''update count_all set all_hot_com_rate = {word_rate}'''.format(word_rate=word_frequency)
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    print('已更新词频')
    # 绘制图片
    fig = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')
    # 保存图片
    plt.savefig('../../static/img/wordcloud/hot_comments_word_'+ str(word_frequency)+'.jpg', dpi=500)
    print('图片已生成！请查看文件')
    img_url = '../../static/img/wordcloud/hot_comments_word_'+ str(word_frequency)+'.jpg'


def refresh_diy_song_word():
    diy_song_name = '未输入歌曲名'  # 保存用户输入的歌名关键词
    conn = sqlite3.connect('../../data/NEC_Music.db')
    cur = conn.cursor()
    sql = '''select song_name,content from songs_info s
                inner join comments_info ci on s.song_name = '{string}'
                group by content'''.format(string=diy_song_name)
    text = ""
    table = cur.execute(sql)
    print('开始清洗歌词')
    for lyric in table:
        clean_text = lyric[1]
        clean_text = clean_text.replace('制作人', '').replace('作词', '').replace('编曲', '').replace('作曲', '') \
            .replace('和声', '').replace('演唱', '').replace('他', '').replace('我', '').replace('你', '') \
            .replace('的', '').replace('啦', '').replace('了', '').replace('们', '').replace(' ', '') \
            .replace('她', '').replace('这', '').replace('把', '').replace('啊','').replace('是', '')
        text += clean_text
    print('已读取完所有评论！准备分词！')
    # jieba库将词拆分出来
    lyric_cut = jieba.cut(text)
    lyric_str = ' '.join(lyric_cut)  # 分词拼接
    word_frequency = len(lyric_str)  # 计算分词数量/词频
    img = Image.open('../../static/img/wordcloud/backgroud/bg_song.jpg')  # 打开遮罩图片
    img_array = np.array(img)  # 将图片转换为色块数组，进行计算
    wc = WordCloud(
        background_color='white',
        mask=img_array,
        font_path='msyh.ttc'
    )
    wc.generate_from_text(lyric_str)
    print(f'分词{word_frequency}完毕！准备绘制图片！')
    # 更新词频统计
    sql = '''update count_all set one_song_com_rate = {word_rate}'''.format(word_rate=word_frequency)
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    print('已更新词频')
    # 绘制图片
    fig = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')
    # 保存图片
    plt.savefig('../../static/img/wordcloud/diy_song_word_'+ diy_song_name +'.jpg', dpi=500)
    print('图片已生成！请查看文件')
    img_url = '../../static/img/wordcloud/diy_song_word_'+ diy_song_name +'.jpg'


# refresh_hot_com_word()
# refresh_all_lyric_word()
refresh_diy_song_word()