import time
import requests
from typing import List, Dict, Any
from .utils import logger


class TavilySearchProvider:
    """处理Tavily搜索API的类"""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.max_retries = 3  # 最大重试次数
        self.retry_delay = 2  # 重试间隔（秒）

    def search(
        self, query: str, max_results: int = 5, search_depth: str = "basic"
    ) -> List[Dict[str, Any]]:
        """执行搜索并返回结果，包含重试机制"""
        options = {
            "headers": {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            "json": {
                "query": query,
                "max_results": max_results,
                "topic": "general",
                "search_depth": search_depth,
                "include_answer": False,
                "include_raw_content": False,
            },
        }

        retries = 0
        while retries <= self.max_retries:
            try:
                # 执行API请求
                response = requests.post("https://api.tavily.com/search", **options)
                response.raise_for_status()  # 如果响应状态码不是2xx，抛出异常

                result = response.json()
                return result.get("results", [])

            except Exception as err:
                retries += 1
                if retries > self.max_retries:
                    logger.error(f"搜索失败，已达到最大重试次数 ({self.max_retries}): {err}")
                    return []  # 达到最大重试次数，返回空结果

                logger.warning(f"搜索失败，正在重试 ({retries}/{self.max_retries}): {err}")
                time.sleep(self.retry_delay * retries)  # 加入递增的重试延迟

        return []  # 默认返回空结果（实际上不会执行到这里）