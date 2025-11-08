from .utils import logger, get_current_date
from .content import ContentCleaner, ResearchDocument
from .search import TavilySearchProvider
from .llm import LLMProvider
from .agents.deepresearch import DeepResearchAgent

# 设置版本号
__version__ = "0.1.0"

def main() -> None:
    """包入口点函数"""
    print("Hello from aalgorithm!")

# 不要提前导入所有模块，让用户按需导入
__all__ = [
    "main",
]
