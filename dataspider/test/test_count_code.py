import argparse

def parse_args():
    parser = argparse.ArgumentParser(usage='命令行统计代码函数', description='统计文件夹或者单个文件信息')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('-p', '--path', help='输入你的文件地址', default='')
    group.add_argument('-f', '--file', help='输入你的文件名', default='')
    parser.add_argument('-s', '--sort', help='排序', default='total')
    parser.add_argument('-r', '--reverse', help='逆序：不需要参数', action='store_false', default=True)
    args = parser.parse_args()
    return args

