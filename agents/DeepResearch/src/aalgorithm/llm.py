import json
import openai
from typing import Dict, Any
from .utils import logger
import os


class LLMProvider:
    """处理与LLM交互的类"""

    def __init__(self, api_key: str):
        print(os.getenv("OPENAI_BASE_URL"))
        self.client = openai.OpenAI(api_key=api_key, base_url=os.getenv("OPENAI_BASE_URL"))

    def generate_completion(
        self,
        system_prompt: str,
        user_prompt: str,
        model: str = "gpt-4.1-mini",
        temperature: float = 0,
        max_tokens: int = 2000,
        json_format: bool = False,
    ) -> Dict[str, Any]:
        """生成非流式回复"""
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        kwargs = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        if json_format:
            kwargs["response_format"] = {"type": "json_object"}

        try:
            response = self.client.chat.completions.create(**kwargs)
            if json_format:
                try:
                    return json.loads(response.choices[0].message.content)
                except json.JSONDecodeError:
                    try:
                        from json_repair import repair_json
                        # 尝试修复JSON格式错误
                        fixed_json=repair_json(response.choices[0].message.content)  # 修复为合法JSON字符串
                        return json.loads(fixed_json)
                    except Exception as e:
                        logger.error(f"JSON解析错误: {e}")
                        return {}
            else:
                return {"text": response.choices[0].message.content}
        except Exception as e:
            logger.error(f"LLM生成出错: {e}")
            return {} if json_format else {"text": ""}

    def generate_stream(
        self,
        system_prompt: str,
        user_prompt: str,
        model: str = "gpt-4.1-mini",
        temperature: float = 0,
        max_tokens: int = 32768,
    ) -> Any:
        """生成流式回复"""
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        try:
            return self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=True,
            )
        except Exception as e:
            logger.error(f"LLM流式生成出错: {e}")
            return None