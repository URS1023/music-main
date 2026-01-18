import os
import logging
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from network import simplernn
import data_manager as dm

class MovieReviewsRNNModel():
    """ 评论模型 """
    def __init__(self) -> None:
        # 超参数
        self.num_classes = 2
        self.sentens_len = 50
        self.embedding_dim = 100
        self.batch_size = 256
        self.lr = 0.01
        self.train_datapath = './data/train.txt'
        self.valid_datapath = './data/validation.txt'
        self.model_savepath = "./models/MovieReviewsRNNModel.tf"
        self.accfig_savepath = "./models/valid_acc.png"
        # 搭建网络
        self.word2id = dm.build_word2id(path = [self.train_datapath, self.valid_datapath]) # 建立词汇表
        self.model = simplernn.MySimpleRNN(self.num_classes,
            len(self.word2id), self.sentens_len, self.embedding_dim)                # 定义模型
        self.model.build(input_shape=(None, self.sentens_len))                      # 建立模型
        self.model.summary()                                                        # 输出模型的简要信息
        self.opt = tf.keras.optimizers.SGD(learning_rate=self.lr)                   # 定义优化器

    def train(self, epochs=150, m=20):
        """ 训练网络 """
        self.valid_accs = []
        # 读取数据集
        ds = dm.MovieReviewsReader(self.train_datapath, self.word2id, self.batch_size, self.sentens_len)
        ds_valid = dm.MovieReviewsReader(self.valid_datapath, self.word2id, self.batch_size, self.sentens_len)
        for epoch in range(epochs):
            print("======== Epoch: ", epoch)
            # 完成一次迭代
            e = self.one_epoch(ds)
            # 测试模型泛化能力
            self.valid_model(ds_valid)
            # 损失很小的时候可以提前结束训练
            if e < 0.00001:
                break
        # 画泛化能力曲线
        self.draw_valid_acc()
        # 保存模型
        self.model.save(self.model_savepath)

    def one_epoch(self, dataset, m=20):
        nbatch = 0
        for inputs, labels in dataset.shuffle_ds:                   # 在整个训练集上，每次取batch_size个语句
            nbatch += 1
            labels = tf.one_hot(labels, depth=self.num_classes)     # 标签转成one_hot格式
            with tf.GradientTape() as tape:                         # 开启自动求导
                out = self.model(inputs)                            # 前向计算
                loss = tf.keras.losses.categorical_crossentropy(labels, out) # 误差计算
                loss = tf.reduce_mean(loss)
                # 打印训练过程（batch、平均误差、训练集合上的正确率）
                if (nbatch%m==0):
                    correct = tf.equal(tf.argmax(labels, 1), tf.argmax(out, 1))
                    acc = tf.reduce_mean(tf.cast(correct, tf.float32))
                    logging.info("nbatch:{}, loss:{:.5f}, train_acc:{:.2f}".format(nbatch, loss, acc))
                grads = tape.gradient(loss, self.model.trainable_variables)             # 计算梯度
                self.opt.apply_gradients(zip(grads, self.model.trainable_variables))    # 更新权重
        return loss

    def valid_model(self, dataset):
        """ 测试模型的泛化能力 """
        accsum = 0
        for inputs, labels in dataset.shuffle_ds:
            out = self.model(inputs)
            labels = tf.one_hot(labels, depth=self.num_classes)
            correct = tf.equal(tf.argmax(labels, 1), tf.argmax(out, 1))
            accsum += tf.reduce_sum(tf.cast(correct, tf.float32))
        acc = accsum/dataset.icount
        logging.info("======== Vaild Acc: {}".format(float(acc)))
        self.valid_accs.append(acc)

    def draw_valid_acc(self):
        """ 画模型训练时泛化能力epoch-acc曲线 """
        x = np.arange(1, len(self.valid_accs)+1, 1)
        y = np.array(self.valid_accs)
        plt.plot(x, y)
        plt.xlabel("epoch")
        plt.ylabel("valid_acc")
        plt.savefig(self.accfig_savepath, format='png')
