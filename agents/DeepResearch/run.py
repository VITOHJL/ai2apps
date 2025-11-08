import sys
sys.path.append("./")
from src.aalgorithm.agents import DeepSearchAgent,DeepResearchAgent
from src.aalgorithm.utils import logger
import argparse
from dotenv import load_dotenv, find_dotenv

import os
env_path=find_dotenv()
print(env_path)
load_dotenv(dotenv_path=".env",override=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run DeepSearchAgent on a research question")
    parser.add_argument(
        "-q", "--question",
        help="研究问题，例如：“6 月 12 日一波音 787 客机在印度坠毁，242 人全部遇难，具体情况如何？事故原因可能是什么？”"
    )
    args = parser.parse_args()

    # 交互式降级：如果没有提供参数就用 input() 询问
    question = args.question or input("🔍 请输入研究问题: ")

    # 创建实例并执行
    agent = DeepResearchAgent()
    report = agent.run(question)

    logger.success("\n研究报告生成完成!")
    logger.info("报告已保存到 /tmp/result.md")


if __name__ == "__main__":
    main()