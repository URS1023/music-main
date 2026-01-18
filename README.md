# 网易云音乐数据分析系统

> 一个基于 Flask + TensorFlow 的网易云音乐数据分析与可视化平台，集成了数据爬虫、情感分析、词云生成、数据可视化等功能。

## 📋 项目简介

本项目是一个完整的网易云音乐数据分析和可视化系统，通过爬虫获取网易云音乐平台的歌单、歌曲、评论等数据，并提供丰富的统计分析、可视化和情感分析功能。系统采用 Flask 作为 Web 框架，TensorFlow 构建深度学习模型，为音乐数据研究提供强大的分析工具。

## ✨ 核心功能

### 1. 数据统计展示
- 🎵 **歌单统计**：歌单总数、播放量、收藏数等
- 🎶 **歌曲统计**：歌曲总数、专辑信息、发行时间等
- 💬 **评论统计**：评论总数、热门评论统计
- 🔥 **实时刷新**：支持数据实时刷新更新

### 2. 数据可视化分析
- **语种分布分析**：华语、欧美、日语、韩语、粤语等语种分布
- **情感标签分析**：怀旧、清新、浪漫、伤感、治愈等情感分布
- **用户画像分析**：
  - 用户年龄分布
  - 用户注册时间分布
  - 听歌量与年龄关系散点图
  - 男女用户听歌行为对比

### 3. 词云生成
- **全量歌词词云**：基于华语、粤语歌词生成词云图
- **热门评论词云**：分析热门评论高频词汇
- **自定义歌曲评论词云**：支持指定歌曲生成评论词云
- **自定义背景**：支持使用自定义背景图片

### 4. 深度学习情感分析
- **基于 RNN 的情感分类模型**：使用 SimpleRNN 进行文本情感分析
- **实时评论分析**：支持输入评论文本进行实时情感预测
- **正面/负面情感分类**：准确识别评论的情感倾向

### 5. 数据爬虫系统
- **歌单信息爬取**：爬取歌单列表和详情信息
- **歌曲信息爬取**：获取歌曲详情、歌词等信息
- **评论数据爬取**：爬取普通评论和热门评论
- **用户信息爬取**：获取用户画像、听歌统计等数据
- **数据清洗处理**：自动清洗和整理爬取数据

## 🏗️ 项目结构

```
├── app.py                      # Flask 主应用程序入口
├── requirements.txt            # 项目依赖包列表
├── README.md                   # 项目说明文档
│
├── data/                       # 数据存储目录
│   └── NEC_Music.db           # SQLite 数据库文件
│
├── based/                      # 核心功能模块
│   ├── data_manager.py        # 数据管理模块（词汇表构建、数据加载）
│   ├── model.py               # 深度学习模型定义和训练
│   ├── predict_demo.py        # 情感分析预测接口
│   ├── network/               # 神经网络模块
│   │   └── simplernn.py      # SimpleRNN 网络结构定义
│   ├── data/                  # 训练数据
│   │   ├── train.txt         # 训练集
│   │   ├── validation.txt    # 验证集
│   │   └── test.txt          # 测试集
│   └── models/                # 训练好的模型文件
│       └── MovieReviewsRNNModel.tf/  # 保存的 TensorFlow 模型
│
├── dataspider/                 # 数据爬虫模块
│   ├── 01playlist.py          # 歌单列表爬虫
│   ├── 02playlist_info.py     # 歌单详情爬虫
│   ├── 03author_info.py       # 作者信息爬虫
│   ├── 04songs_info.py        # 歌曲信息爬虫
│   ├── 05comments_info.py     # 评论信息爬虫
│   ├── 06 data_clean.py       # 数据清洗脚本
│   ├── 07city_info.py         # 城市信息处理
│   ├── chromedriver.exe       # Chrome 浏览器驱动
│   └── test/                  # 爬虫测试文件
│
├── static/                     # 静态资源文件
│   ├── css/                   # CSS 样式文件
│   ├── js/                    # JavaScript 文件（包含 ECharts）
│   ├── img/                   # 图片资源（词云背景图等）
│   └── vendor/                # 第三方库（Bootstrap、jQuery 等）
│
└── templates/                  # HTML 模板文件
    ├── index.html             # 首页模板
    ├── playlist_tables.html   # 歌单展示页面
    ├── songs_tables.html      # 歌曲展示页面
    ├── comments_tables.html   # 评论展示页面
    ├── language_charts.html   # 语种分析图表
    ├── sentiment_charts.html  # 情感分析图表
    ├── age_charts.html        # 年龄分布图表
    ├── days_charts.html       # 注册天数分布图表
    ├── listen_age_charts.html # 听歌量与年龄关系图表
    ├── all_lyric_word.html    # 全量歌词词云
    ├── hot_comments_word.html # 热门评论词云
    ├── diy_song_word.html     # 自定义歌曲词云
    └── sentiment_analysis.html # 情感分析页面
```

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Chrome 浏览器（用于数据爬虫）
- 系统字体：msyh.ttc（微软雅黑，用于词云生成）

### 安装步骤

1. **克隆项目**

```bash
git clone <repository-url>
cd music
```

2. **安装依赖**

```bash
pip install -r requirements.txt
```

主要依赖包：
- `flask==3.0.0` - Web 框架
- `flask-caching==2.1.0` - 缓存支持
- `tensorflow==2.15.0` - 深度学习框架
- `jieba==0.42.1` - 中文分词
- `wordcloud==1.9.3` - 词云生成
- `matplotlib==3.8.2` - 图表绘制
- `numpy==1.26.2` - 数值计算
- `Pillow==10.1.0` - 图像处理

3. **准备数据库**

确保 `data/NEC_Music.db` 数据库文件存在。如果数据库不存在：

- **方式一**：运行爬虫脚本获取数据（推荐学习使用）
  ```bash
  # 按顺序运行爬虫脚本
  python dataspider/01playlist.py      # 爬取歌单列表
  python dataspider/02playlist_info.py # 爬取歌单详情
  python dataspider/03author_info.py   # 爬取作者信息
  python dataspider/04songs_info.py    # 爬取歌曲信息
  python dataspider/05comments_info.py # 爬取评论信息
  python dataspider/06 data_clean.py   # 数据清洗
  ```

- **方式二**：使用已有的数据库文件（如果有提供）

4. **运行应用**

```bash
python app.py
```

5. **访问系统**

在浏览器中打开：`http://127.0.0.1:5000`

## 📖 使用指南

### 数据统计页面

- **首页** (`/`)：显示数据统计概览和精彩评论
- **数据刷新** (`/refresh_index`)：手动刷新统计数据

### 数据展示页面

- **歌单列表** (`/playlist`)：展示歌单信息（含作者信息）
- **歌曲列表** (`/songs`)：展示歌曲详情和歌词
- **评论列表** (`/comments`)：展示评论信息和用户画像

### 数据分析页面

- **语种分析** (`/language_charts`)：不同语种的数据分布对比
- **情感分析** (`/sentiment_charts`)：不同情感标签的数据分布
- **年龄分布** (`/age_charts`)：用户年龄分布直方图
- **注册时间分布** (`/days_charts`)：用户注册天数分布
- **听歌量分析** (`/listen_age_charts`)：年龄与听歌量的关系散点图

### 词云生成

- **全量歌词词云** (`/all_lyric_word`)：查看/刷新全部歌词词云
- **热门评论词云** (`/hot_comments_word`)：查看/刷新热门评论词云
- **自定义歌曲词云** (`/diy_song_word`)：输入歌曲名关键词生成词云

### 情感分析

- **情感分析页面** (`/sentiment_analysis`)：输入评论文本进行情感分类

## 🔧 技术架构

### 后端技术栈

| 技术 | 用途 |
|------|------|
| **Flask** | Web 应用框架 |
| **Flask-Caching** | 视图缓存，提升性能 |
| **SQLite** | 轻量级数据库存储 |
| **Selenium** | 浏览器自动化，用于数据爬虫 |
| **TensorFlow** | 深度学习框架，构建 RNN 模型 |
| **jieba** | 中文分词库 |
| **WordCloud** | 词云生成库 |
| **Matplotlib** | 数据可视化库 |
| **NumPy/Pandas** | 数据处理和计算 |

### 前端技术栈

- **Bootstrap** - 响应式 UI 框架
- **ECharts** - 数据可视化图表库
- **jQuery** - JavaScript 库
- **DataTables** - 表格展示插件

### 深度学习模型

- **模型类型**：SimpleRNN（简单循环神经网络）
- **任务类型**：文本情感分类（二分类：正面/负面）
- **输入**：分词后的中文文本序列
- **词向量维度**：100
- **序列长度**：50
- **RNN 单元数**：128
- **输出**：情感分类概率（正面/负面）

## 📊 数据库设计

主要数据表：

- `playlist` - 歌单基本信息
- `playlist_info` - 歌单详细信息
- `songs` - 歌曲-歌单关联表
- `songs_info` - 歌曲详细信息（含歌词）
- `comments_info` - 评论信息（含用户画像）
- `author_info` - 作者/用户信息
- `count_all` - 统计数据汇总表

## ⚙️ 配置说明

### 缓存配置

系统使用 Flask-Caching 进行视图缓存，默认缓存时间 600 秒（10 分钟），可提升重复访问性能。

### 字体配置

词云生成需要使用中文字体，默认使用 `msyh.ttc`（微软雅黑）。如需更换字体，请修改 `app.py` 中 `WordCloud` 的 `font_path` 参数。

### 模型路径

情感分析模型路径：`based/MovieReviewsRNNModel.tf`

如果模型不存在，需要先训练模型：
```python
from based.model import MovieReviewsRNNModel
model = MovieReviewsRNNModel()
model.train(epochs=150)
```

## 📝 注意事项

1. **数据爬取**：
   - 爬虫使用 Selenium，需要 Chrome 浏览器和 chromedriver
   - 请遵守网站爬虫协议，设置合理的请求间隔
   - 仅用于学习研究，禁止商业用途

2. **模型加载**：
   - 首次使用情感分析功能需要等待模型加载（可能较慢）
   - 确保模型文件路径正确

3. **词云生成**：
   - 生成词云可能需要一定时间，请耐心等待
   - 需要确保中文字体文件存在

4. **性能优化**：
   - 系统已集成缓存机制，重复访问会使用缓存数据
   - 大数据量操作可能需要较长时间

5. **Python 版本**：
   - 建议使用 Python 3.8 或以上版本
   - TensorFlow 2.15.0 兼容性良好

## 🔍 功能演示

### 数据统计
- 实时显示歌单、歌曲、评论总数
- 随机展示热门精彩评论

### 可视化图表
- 交互式 ECharts 图表
- 支持多维度数据分析
- 响应式设计，适配不同屏幕

### 词云效果
- 支持自定义背景图片
- 自动过滤停用词
- 高分辨率输出（500 DPI）

### 情感分析
- 实时文本情感分类
- 支持自定义评论文本输入
- 准确识别正面/负面情感

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 📧 联系方式

如有问题或建议，欢迎提交 Issue 或联系项目维护者。

## 🎯 后续优化方向

- [ ] 支持更多情感标签（不只是正面/负面）
- [ ] 添加用户推荐算法
- [ ] 支持更多数据源（其他音乐平台）
- [ ] 优化爬虫性能（使用异步爬虫）
- [ ] 添加数据导出功能
- [ ] 支持实时数据流分析
- [ ] 移动端适配优化

---

**⭐ 如果这个项目对你有帮助，欢迎 Star！**
