
import tensorflow as tf
import based.data_manager as dm
import numpy as np

labels = {0: "正面", 1: "负面"}

train_datapath = 'based/data/train.txt'
valid_datapath = 'based/data/validation.txt'
model_path = "based/MovieReviewsRNNModel.tf"
max_sen_len = 50
# 1. 加载模型
model = tf.keras.models.load_model(model_path)
word2id = dm.build_word2id(path = [train_datapath, valid_datapath])  # PS: 这个词汇从文件数据上读取明显不太合理
# 2. 预测内容

# 练习1: 自定义内容预测


def predict_sentences(sentence):
    content = [word2id.get(w, 0) for w in sentence.split()]
    content = content[:max_sen_len]
    if len(content) < max_sen_len:
        content += [word2id['_PAD_']] * (max_sen_len - len(content))
    content = np.array(content).reshape(1, -1)
    out = model.predict(content)
    cls = np.argmax(out, axis=1)[0]
    print("预测输出: {}".format(labels[cls]))
    return labels[cls]

if __name__ == "__main__":
    predict_sentences("评论")