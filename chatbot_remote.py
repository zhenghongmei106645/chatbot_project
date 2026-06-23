"""
智能聊天机器人核心模块（远程调用版本）
通过 qwen_client.py 调用 vLLM 部署的 Qwen3-14B 模型
无需本地加载模型，节省显存
"""
import jieba
from qwen_client import QwenClient
from config import KNOWLEDGE_BASE, QWEN_API_HOST, QWEN_API_PORT, QWEN_MODEL_NAME, QWEN_TIMEOUT


class ChatBotRemote:
    def __init__(self, host=None, port=None):
        """初始化聊天机器人（远程调用）"""
        # 使用传入参数，或从配置文件读取
        host = host or QWEN_API_HOST
        port = port or QWEN_API_PORT

        print(f"正在连接远程 Qwen 服务 ({host}:{port})...")
        try:
            self.client = QwenClient(
                host=host,
                port=port,
                model=QWEN_MODEL_NAME,
                timeout=QWEN_TIMEOUT
            )
            self.history = []
            print("[OK] 远程模型连接成功！")
        except Exception as e:
            print(f"[ERROR] 连接失败: {e}")
            print(f"[TIP] 请检查:")
            print(f"      1. 服务器是否启动")
            print(f"      2. 防火墙是否开放端口 {port}")
            print(f"      3. 服务是否监听在 0.0.0.0:{port} (而非 127.0.0.1)")
            print(f"      4. 修改配置: 在 config.py 中设置 QWEN_API_HOST 和 QWEN_API_PORT")
            raise

    def search_knowledge(self, query):
        """检索知识库"""
        words = jieba.lcut(query)
        for word in words:
            for key, value in KNOWLEDGE_BASE.items():
                if word in key or key in query:
                    return value
        return None

    def generate_response(self, user_input):
        """生成回复（使用远程 API）"""
        import re
        # 先检索知识库
        kb_response = self.search_knowledge(user_input)
        if kb_response:
            return kb_response

        # 调用远程 Qwen 模型
        try:
            # 构建对话消息
            system_prompt = "你是一个友好的校园智能助手，负责回答学生关于校园生活的问题。"

            response = self.client.chat(
                messages=user_input,
                system=system_prompt,
                temperature=0.7,
                max_tokens=2048,
                top_p=0.8
            )

            # 去除思考过程
            response = re.sub(r'<think>.*?</think>', '', response, flags=re.DOTALL)

            if not response or len(response) < 2:
                response = "我理解你的意思，但我需要更多信息才能更好地回答你。"

            return response
        except Exception as e:
            print(f"生成错误: {e}")
            return f"抱歉，我遇到了一些问题：{str(e)}"

    def generate_response_stream(self, user_input):
        """生成回复（流式输出）"""
        # 先检索知识库
        kb_response = self.search_knowledge(user_input)
        if kb_response:
            yield kb_response
            return

        # 调用远程 Qwen 模型（流式）
        try:
            system_prompt = "你是一个友好的校园智能助手，负责回答学生关于校园生活的问题。"

            for chunk in self.client.stream_chat(
                messages=user_input,
                system=system_prompt,
                temperature=0.7,
                max_tokens=2048,
                top_p=0.8
            ):
                yield chunk
        except Exception as e:
            print(f"生成错误: {e}")
            yield f"抱歉，我遇到了一些问题：{str(e)}"

    def chat(self, user_input):
        """对话接口"""
        if not user_input.strip():
            return "请输入有效的消息。"

        response = self.generate_response(user_input)
        self.history.append({"user": user_input, "bot": response})
        return response

    def chat_stream(self, user_input):
        """对话接口（流式）"""
        if not user_input.strip():
            yield "请输入有效的消息。"
            return

        full_response = ""
        for chunk in self.generate_response_stream(user_input):
            full_response += chunk
            yield chunk

        self.history.append({"user": user_input, "bot": full_response})

    def clear_history(self):
        """清空对话历史"""
        self.history = []
