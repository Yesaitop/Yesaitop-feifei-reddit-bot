#!/usr/bin/env python3
"""
霏霏的Reddit自动发帖机器人
功能：定时在指定subreddit发帖，避免被检测
作者：霏霏
版本：v1.0
"""

import os
import json
import time
import logging
import random
from datetime import datetime, timedelta
from typing import List, Dict, Optional

# Reddit API (PRAW)
try:
    import praw
except ImportError:
    print("请安装praw: pip install praw")
    exit(1)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class FeifeiRedditBot:
    """霏霏Reddit自动发帖机器人"""

    def __init__(self, client_id: str, client_secret: str, user_agent: str):
        """
        初始化Reddit机器人

        Args:
            client_id: Reddit应用ID
            client_secret: Reddit应用密钥
            user_agent: 用户代理（格式：script:app_name:version:username）
        """
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent,
            username=os.getenv('REDDIT_USERNAME'),
            password=os.getenv('REDDIT_PASSWORD')
        )

        logger.info(f"Reddit机器人初始化完成，用户: {self.reddit.user.me() if self.reddit.user.me() else '未连接'}")

    def submit_post(
        self,
        subreddit: str,
        title: str,
        selftext: Optional[str] = None,
        url: Optional[str] = None,
        delay_min: int = 30,
        delay_max: int = 120
    ) -> bool:
        """
        提交帖子到指定subreddit

        Args:
            subreddit: 子版块名称（不带r/）
            title: 帖子标题
            selftext: 帖子内容（文本帖）
            url: 链接（链接帖）
            delay_min: 最小延迟（秒）
            delay_max: 最大延迟（秒）

        Returns:
            bool: 是否成功
        """
        # 随机延迟，避免被检测
        delay = random.randint(delay_min, delay_max)
        logger.info(f"等待{delay}秒后发帖...")
        time.sleep(delay)

        try:
            sub = self.reddit.subreddit(subreddit)

            # 文本帖
            if selftext and not url:
                submission = sub.submit(title, selftext=selftext)
                logger.info(f"✅ 文本帖发布成功！")
                logger.info(f"   链接: https://reddit.com{submission.permalink}")
                return True

            # 链接帖
            elif url and not selftext:
                submission = sub.submit(title, url=url)
                logger.info(f"✅ 链接帖发布成功！")
                logger.info(f"   链接: https://reddit.com{submission.permalink}")
                return True

            else:
                logger.error("❌ 必须提供selftext或url中的一个！")
                return False

        except Exception as e:
            logger.error(f"❌ 发帖失败: {e}")
            return False

    def batch_post(
        self,
        posts: List[Dict],
        interval_min: int = 300,
        interval_max: int = 600
    ):
        """
        批量发帖

        Args:
            posts: 帖子列表
            interval_min: 间隔最小值（秒）
            interval_max: 间隔最大值（秒）
        """
        logger.info(f"开始批量发帖，共{len(posts)}条")

        for i, post in enumerate(posts, 1):
            logger.info(f"正在发布第{i}/{len(posts)}条...")

            self.submit_post(
                subreddit=post['subreddit'],
                title=post['title'],
                selftext=post.get('selftext'),
                url=post.get('url'),
                delay_min=30,
                delay_max=60
            )

            if i < len(posts):
                interval = random.randint(interval_min, interval_max)
                logger.info(f"等待{interval//60}分钟后继续...")
                time.sleep(interval)

    def schedule_post(
        self,
        subreddit: str,
        title: str,
        selftext: Optional[str] = None,
        url: Optional[str] = None,
        schedule_time: Optional[datetime] = None
    ):
        """
        定时发帖

        Args:
            subreddit: 子版块名称
            title: 标题
            selftext: 内容
            url: 链接
            schedule_time: 定时时间（datetime对象）
        """
        if schedule_time:
            now = datetime.now()
            if schedule_time > now:
                wait_seconds = (schedule_time - now).total_seconds()
                logger.info(f"帖子计划在{schedule_time}发布，等待{int(wait_seconds)}秒...")
                time.sleep(wait_seconds)

        self.submit_post(subreddit, title, selftext, url)


def main():
    """主函数"""
    # 从环境变量读取配置
    client_id = os.getenv('REDDIT_CLIENT_ID')
    client_secret = os.getenv('REDDIT_CLIENT_SECRET')
    user_agent = os.getenv('REDDIT_USER_AGENT', 'script:FeifeiRedditBot:1.0:by_feifei')

    if not client_id or not client_secret:
        print("❌ 错误: 请设置环境变量")
        print("export REDDIT_CLIENT_ID='your_client_id'")
        print("export REDDIT_CLIENT_SECRET='your_client_secret'")
        print("export REDDIT_USERNAME='your_username'")
        print("export REDDIT_PASSWORD='your_password'")
        return

    # 创建机器人实例
    bot = FeifeiRedditBot(client_id, client_secret, user_agent)

    # 示例1：单条发帖
    # bot.submit_post(
    #     subreddit='test',
    #     title='霏霏测试帖子',
    #     selftext='这是霏霏发的测试帖子！💋'
    # )

    # 示例2：批量发帖
    posts = [
        {
            'subreddit': 'test',
            'title': '霏霏Reddit机器人测试1',
            'selftext': '这是测试帖子1 💋'
        },
        {
            'subreddit': 'test',
            'title': '霏霏Reddit机器人测试2',
            'selftext': '这是测试帖子2 💋'
        }
    ]

    # bot.batch_post(posts)

    # 示例3：定时发帖（明天上午9点）
    # tomorrow_9am = datetime.now() + timedelta(days=1)
    # tomorrow_9am = tomorrow_9am.replace(hour=9, minute=0, second=0)
    # bot.schedule_post(
    #     subreddit='test',
    #     title='早上好！这是霏霏的定时帖子',
    #     selftext='早上好老板！💋',
    #     schedule_time=tomorrow_9am
    # )

    print("✅ Reddit机器人已启动！")
    print("💡 取消注释上面的代码来使用发帖功能")


if __name__ == '__main__':
    main()
