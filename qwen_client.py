"""
Qwen3-14B API 客户端
简单的 Python 封装，调用本地 vLLM 部署的 Qwen3-14B 模型。

Usage:
    from qwen_client import QwenClient

    client = QwenClient()                    # 默认连接 localhost:8000
    response = client.chat("你好，介绍一下你自己")
    print(response)

    # 多轮对话
    messages = [
        {"role": "user", "content": "我叫小明"},
        {"role": "assistant", "content": "你好小明！"},
        {"role": "user", "content": "我叫什么名字？"},
    ]
    response = client.chat(messages)
    print(response)

    # 流式输出
    for chunk in client.stream_chat("写一首诗"):
        print(chunk, end="", flush=True)

    # 自定义参数
    response = client.chat("你好", temperature=0.3, max_tokens=512)
"""

import json
import time
import requests
from typing import List, Dict, Union, Generator, Optional


class QwenClient:
    """Qwen3-14B vLLM API 客户端"""

    def __init__(
        self,
        host: str = "localhost",
        port: int = 8000,
        model: str = "qwen3-14b",
        timeout: int = 120,
    ):
        """
        初始化客户端

        Args:
            host: API 服务器地址
            port: API 端口
            model: 模型名称
            timeout: 请求超时 (秒)
        """
        self.base_url = f"http://{host}:{port}"
        self.model = model
        self.timeout = timeout
        self._chat_url = f"{self.base_url}/v1/chat/completions"
        self._session = requests.Session()
        # 绕过代理，直连内网 API
        self._session.trust_env = False

        # 健康检查
        self._check_health()

    def _check_health(self):
        """检查服务是否可用"""
        try:
            resp = self._session.get(f"{self.base_url}/health", timeout=5)
            resp.raise_for_status()
        except requests.RequestException as e:
            raise ConnectionError(
                f"Cannot connect to Qwen API at {self.base_url}. "
                f"Is the server running?\n"
                f"  bash /home/ubuntu/san/cqupt_zyf/qwen-zhm/start_server.sh\n"
                f"Error: {e}"
            )

    # ------------------------------------------------------------------
    # 公共接口
    # ------------------------------------------------------------------

    def chat(
        self,
        messages: Union[str, List[Dict[str, str]]],
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        top_p: float = 0.9,
        **kwargs,
    ) -> str:
        """
        对话接口，返回完整回复文本。

        Args:
            messages: 用户消息 (str) 或完整消息列表 (List[Dict])
            system:   系统提示词 (仅在 messages 为 str 时生效)
            temperature: 温度参数 (0-2), 越低越确定
            max_tokens:  最大生成 tokens
            top_p:       nucleus sampling
            **kwargs:    其他 vLLM 支持的参数

        Returns:
            模型回复文本
        """
        payload = self._build_payload(messages, system, temperature, max_tokens, top_p, **kwargs)
        payload["stream"] = False

        resp = self._session.post(self._chat_url, json=payload, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]

    def stream_chat(
        self,
        messages: Union[str, List[Dict[str, str]]],
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        top_p: float = 0.9,
        **kwargs,
    ) -> Generator[str, None, None]:
        """
        流式对话接口，逐步返回生成的文本。

        Args:
            同 chat()

        Yields:
            每次 yield 一小段生成的文本
        """
        payload = self._build_payload(messages, system, temperature, max_tokens, top_p, **kwargs)
        payload["stream"] = True

        with self._session.post(self._chat_url, json=payload, stream=True, timeout=self.timeout) as resp:
            resp.raise_for_status()
            for line in resp.iter_lines():
                line = line.decode("utf-8").strip()
                if line.startswith("data: "):
                    data_str = line[6:]
                    if data_str == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data_str)
                        delta = chunk["choices"][0].get("delta", {})
                        content = delta.get("content", "")
                        if content:
                            yield content
                    except json.JSONDecodeError:
                        continue

    def chat_with_history(
        self,
        user_message: str,
        history: Optional[List[Dict[str, str]]] = None,
        **kwargs,
    ) -> str:
        """
        带对话历史的便捷接口。

        Args:
            user_message: 当前用户消息
            history:      [{"role": "user/assistant", "content": "..."}, ...]
            **kwargs:     传递给 chat() 的额外参数

        Returns:
            模型回复文本
        """
        messages = (history or []) + [{"role": "user", "content": user_message}]
        return self.chat(messages, **kwargs)

    # ------------------------------------------------------------------
    # 内部方法
    # ------------------------------------------------------------------

    def _build_payload(
        self,
        messages: Union[str, List[Dict[str, str]]],
        system: Optional[str],
        temperature: float,
        max_tokens: int,
        top_p: float,
        **kwargs,
    ) -> dict:
        """构建请求体"""
        if isinstance(messages, str):
            msg_list = []
            if system:
                msg_list.append({"role": "system", "content": system})
            msg_list.append({"role": "user", "content": messages})
        else:
            msg_list = messages

        payload = {
            "model": self.model,
            "messages": msg_list,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "top_p": top_p,
        }
        payload.update(kwargs)
        return payload

    @property
    def models(self) -> list:
        """获取可用模型列表"""
        resp = self._session.get(f"{self.base_url}/v1/models", timeout=10)
        resp.raise_for_status()
        return resp.json()["data"]


# ------------------------------------------------------------------
# 命令行入口
# ------------------------------------------------------------------
if __name__ == "__main__":
    import sys

    client = QwenClient()
    print(f"✅ Connected to {client.base_url}")
    print(f"   Models: {[m['id'] for m in client.models]}")
    print()

    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
    else:
        prompt = "你好，用一句话介绍自己"

    print(f"👤 User: {prompt}")
    print(f"🤖 Assistant: ", end="", flush=True)

    start = time.time()
    response = client.chat(prompt, max_tokens=256)
    elapsed = time.time() - start

    print(response)
    print(f"\n⏱️  {elapsed:.1f}s, {len(response)} chars")
