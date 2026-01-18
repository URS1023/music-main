
import sqlite3


def order_by_language():
    # 按照语种分布做图(6条线，歌单数量，歌曲数量，播放数量，收藏数量，分享数量，评论数量)
    conn = sqlite3.connect('../../data/NEC_Music.db')
    cur = conn.cursor()
    count_list = []  # 第1条线，存放某个语种的歌单数量
    count_song = []  # 第2条线，存放每个语种的歌曲数量
    count_play = []  # 第3条线，存放每个语种的播放总数量
    count_star = []  # 第4条线，存放每个语种的总收藏数量
    count_share = []  # 第5条线，存放每个语种的总分享数量
    count_comment = []  # 第6条线，存放每个语种的总评论数量(歌单)
    songs_language = ['华语', '欧美', '日语', '韩语', '粤语']
    for lan in songs_language:
        sql = '''
            select count(list_tags),sum(song_count),sum(play_count),sum(star_count),sum(share_count),sum(comment_count)
              from (select list_tags,star_count,share_count,comment_count,song_count,play_count 
                from playlist_info where list_tags like '%{lan}%');'''.format(lan=lan)
        # print(sql)
        table = cur.execute(sql)
        for row in table:
            # print(row)
            count_list.append(row[0])
            count_song.append(row[1])
            count_play.append(row[2])
            count_star.append(row[3])
            count_share.append(row[4])
            count_comment.append(row[5])
    print(count_list)


order_by_language()