"""
智能代理包
===========

该包提供了各种智能代理，用于不同类型的任务。

当前包含的代理:
- DeepSearchAgent: 用于深度研究和信息收集
- SimpleSearchAgent: 简化版搜索代理
"""

from .deepresearch import DeepResearchAgent
from .deepsearch import DeepSearchAgent

__all__ = ["DeepResearchAgent", "DeepSearchAgent"]