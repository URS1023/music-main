
import tensorflow as tf
from tensorflow.keras import layers

class MySimpleRNN(tf.keras.Model):
    def __init__(self, num_classes, vocab_size, sentens_length, embeding_dim):
        """
        num_classes - 分类个数
        vocab_size - 字典长度
        sentens_length - 输入句子长度
        embeding_dim - 词向量维度
        """
        super(MySimpleRNN, self).__init__()
        self.embeding = layers.Embedding(vocab_size, 
            embeding_dim, input_length=sentens_length, mask_zero=True)
        self.simple_rnn = layers.SimpleRNN(128, activation='tanh', use_bias=True)
        self.fc1 = layers.Dense(num_classes, activation=None, use_bias=False)
        self.softmax = layers.Softmax()

    def call(self, x):
        x = self.embeding(x)    # word2vec
        x = self.simple_rnn(x)  # 
        x = self.fc1(x)
        x = self.softmax(x)
        return x
