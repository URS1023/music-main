import time

time_json = 1409241600007
time_str = time.localtime(int(str(time_json)[:10]))
time_ymd = time.strftime("%Y-%m-%d", time_str)

print(str(time_json))  # 转为字符串
# 1409241600007
print(str(time_json)[:10])  # 保留前9位字符
# 1409241600
print(int(str(time_json)[:10]))  # 转回整型
# 1409241600
print(time.localtime(int(str(time_json)[:10])))  # 通过localtime函数，可以分析出年月日时分秒
# time.struct_time(tm_year=2014, tm_mon=8, tm_mday=29, tm_hour=0, tm_min=0, tm_sec=0, tm_wday=4, tm_yday=241, tm_isdst=0)
print(time_str)