"""
智能聊天机器人核心模块
基于阿里千问模型实现对话生成
"""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import jieba
from config import *

class ChatBot:
    def __init__(self):
        """初始化聊天机器人"""
        print("正在加载模型...")
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        # 千问模型使用 AutoTokenizer 和 AutoModelForCausalLM
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            device_map="auto",
            trust_remote_code=True
        )
        self.model.eval()
        self.history = []
        print(f"模型加载完成，使用设备: {self.device}")

    def search_knowledge(self, query):
        """检索知识库"""
        words = jieba.lcut(query)
        for word in words:
            for key, value in KNOWLEDGE_BASE.items():
                if word in key or key in query:
                    return value
        return None

    def generate_response(self, user_input):
        """生成回复"""
        # 先检索知识库
        kb_response = self.search_knowledge(user_input)
        if kb_response:
            return kb_response

        # 使用千问模型生成（对话格式）
        try:
            # 千问使用对话格式
            messages = [
                {"role": "system", "content": "你是一个友好的校园智能助手，负责回答学生关于校园生活的问题。"},
                {"role": "user", "content": user_input}
            ]

            text = self.tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True
            )

            model_inputs = self.tokenizer([text], return_tensors="pt").to(self.device)

            with torch.no_grad():
                generated_ids = self.model.generate(
                    model_inputs.input_ids,
                    max_new_tokens=MAX_LENGTH,
                    temperature=TEMPERATURE,
                    top_p=TOP_P,
                    do_sample=True,
                )

            generated_ids = [
                output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
            ]

            response = self.tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

            if not response or len(response) < 2:
                response = "我理解你的意思，但我需要更多信息才能更好地回答你。"

            return response
        except Exception as e:
            print(f"生成错误: {e}")
            return f"抱歉，我遇到了一些问题。请换个方式提问试试。"

    def chat(self, user_input):
        """对话接口"""
        if not user_input.strip():
            return "请输入有效的消息。"

        response = self.generate_response(user_input)
        self.history.append({"user": user_input, "bot": response})
        return response

    def clear_history(self):
        """清空对话历史"""
        self.history = []
