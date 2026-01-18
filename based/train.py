
import os
import logging
from model import MovieReviewsRNNModel
import tensorflow as tf

def set_log():
    LOG_FORMAT = "[%(asctime)s %(levelname)s] - %(message)s"
    logging.basicConfig(filename='./models/my.log', level=logging.INFO, format=LOG_FORMAT, filemode='a') # 配置写入文件
    console = logging.StreamHandler()                   # 创建终端日志
    console.setLevel(logging.INFO)                      # 终端日志等级
    console.setFormatter(logging.Formatter(LOG_FORMAT)) # 设置日志打印格式
    logging.getLogger('').addHandler(console)           # 将定义好的console日志handler添加到root logger

if __name__ == "__main__":
    set_log()
    # 实例化模型对象，训练,
    model = MovieReviewsRNNModel()
    model.train()
    
