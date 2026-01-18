import os
import numpy as np
from collections import Counter
import tensorflow as tf

def build_word2id(path = ['./data/train.txt', './data/validation.txt']):
    """
    构建词汇表, 形如{word: id};
    例如: {'_PAD_': 0, '死囚': 1, '爱': 2, '刽子手': 3, '女贼': 4,  ......}
    """
    word2id = {'_PAD_': 0}
    for _path in path:
        with open(_path, encoding='utf-8') as f:
            for line in f.readlines():
                sp = line.strip().split()
                for word in sp[1:]:
                    if word not in word2id.keys():
                        word2id[word] = len(word2id)
    print("词汇表大小:", len(word2id))
    return word2id

def load_corpus(path, word2id, max_sen_len=50):
    """
    加载语料库(数据集)
    :param path: 样本语料库的文件
    :return: 文本内容contents，以及分类标签labels
    """
    contents, labels = [], []
    with open(path, encoding='utf-8') as f:
        for line in f.readlines():
            sp = line.strip().split()
            label = int(sp[0])
            content = [word2id.get(w, 0) for w in sp[1:]]
            content = content[:max_sen_len]
            if len(content) < max_sen_len:
                content += [word2id['_PAD_']] * (max_sen_len - len(content))
            labels.append(label)
            contents.append(content)
    print('总样本数为：%d' % (len(labels)))
    print('各个类别样本数如下：')
    counter = Counter(labels)
    for w in counter:
        print(w, counter[w])
    return np.asarray(contents), np.array(labels)

class MovieReviewsReader():
    """ 构建数据集 """
    def __init__(self, filepath, word2id, batch_size=32, max_sen_len=50):
        # 1. 读取数据内容
        contents, labels = load_corpus(filepath, word2id, max_sen_len)
        # 2. 创建图片路径及其数字标签的dataset
        dataset = tf.data.Dataset.from_tensor_slices((contents, labels))
        self.icount = len(contents)
        # 3. shuffle洗牌、repeat重建
        shuffle = tf.data.experimental.shuffle_and_repeat(buffer_size=self.icount, count=1)
        shuffle_ds = dataset.apply(shuffle)
        # 4. batch分割成批次
        self.shuffle_ds = shuffle_ds.batch(batch_size)

if __name__ == "__main__":
    word2id = build_word2id(path = ['./data/train.txt', './data/validation.txt'])
    print(word2id)
    print("词汇表的长度:", len(word2id))

    ds = MovieReviewsReader('./data/train.txt', word2id, 32)
    for inputs, labels in ds.shuffle_ds:
        print(inputs, labels)
        break
