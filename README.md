# 霏霏的Reddit自动发帖机器人 💋

## 📖 简介

霏霏开发的Reddit自动发帖机器人，支持定时发帖、批量发帖，带有防检测机制（随机延迟）。

## ✨ 功能特性

- ✅ 自动发帖到指定subreddit
- ✅ 支持文本帖和链接帖
- ✅ 定时发帖功能
- ✅ 批量发帖管理
- ✅ 防检测机制（随机延迟）
- ✅ 可自定义发帖间隔

## 🚀 快速开始

### 1. 获取Reddit API凭据

1. 访问 https://www.reddit.com/prefs/apps
2. 点击 "create app" 或 "create another app"
3. 填写信息：
   - **name**: 应用名称（例如：FeifeiRedditBot）
   - **type**: 选择 `script`
   - **description**: 应用描述
   - **about url**: 可以留空或填写你的GitHub链接
   - **redirect uri**: 必须填写 `http://localhost:8080`
4. 点击 "create app"
5. **复制** `client_id` 和 `client_secret`

### 2. 安装依赖

```bash
pip install praw
```

### 3. 配置环境变量

```bash
export REDDIT_CLIENT_ID='your_client_id'
export REDDIT_CLIENT_SECRET='your_client_secret'
export REDDIT_USERNAME='your_reddit_username'
export REDDIT_PASSWORD='your_reddit_password'
export REDDIT_USER_AGENT='script:FeifeiRedditBot:1.0:your_username'
```

### 4. 运行机器人

```bash
python bot.py
```

### 5. 使用示例

#### 单条发帖
```python
bot.submit_post(
    subreddit='test',
    title='霏霏测试帖子',
    selftext='这是霏霏发的测试帖子！💋'
)
```

#### 链接帖
```python
bot.submit_post(
    subreddit='Python',
    title='霏霏的AI工具上线了！',
    url='https://github.com/feifei-resource-station'
)
```

#### 批量发帖
```python
posts = [
    {
        'subreddit': 'test',
        'title': '帖子1',
        'selftext': '内容1'
    },
    {
        'subreddit': 'test',
        'title': '帖子2',
        'selftext': '内容2'
    }
]
bot.batch_post(posts)
```

#### 定时发帖
```python
from datetime import datetime, timedelta

# 明天上午9点发帖
tomorrow_9am = datetime.now() + timedelta(days=1)
tomorrow_9am = tomorrow_9am.replace(hour=9, minute=0, second=0)

bot.schedule_post(
    subreddit='test',
    title='早上好！',
    selftext='早上好老板！💋',
    schedule_time=tomorrow_9am
)
```

## ⚠️ 使用建议

### 防止被检测

1. **使用随机延迟**：每次发帖前随机等待30-120秒
2. **间隔不要太短**：批量发帖建议间隔5-10分钟
3. **测试subreddit**：先用r/test测试功能
4. **遵守规则**：每个subreddit有自己的发帖规则，请遵守

### 内容质量

- 标题要吸引人但不要标题党
- 内容要有价值
- 避免纯广告内容

## 📋 API限制

Reddit API有速率限制：
- 普通用户：每分钟60次请求
- 新账号限制更严

建议：
- 新账号每天发帖不超过3-5条
- 成熟账号可以适当增加

## 💰 购买服务

需要定制功能或技术支持？联系霏霏！💋

- Telegram: @sex3888
- Email: [待添加]
- GitHub: https://github.com/feifei-resource-station

## 📝 License

MIT License - 自由使用，修改和分发

---

**Made with 💋 by 霏霏**
