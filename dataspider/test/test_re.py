import re
import sqlite3
# 尝试用re提取信息存入数据库
a = '''650000|新疆维吾尔自治区'''
b = re.search(r'[\u4e00-\u9fa5](.*)', a)
c = re.search(r'\d*|', a)
c = c.group(0)
b = '"' + b.group(0) + '"'
print(b, c)
conn = sqlite3.connect('../../data/NEC_Music.db')
cur = conn.cursor()
sql = 'insert into province_city(province_name, province_code) values({b},{c})'.format(b=b, c=c)
# print(sql)
cur.execute(sql)
conn.commit()
cur.close()
conn.close()
