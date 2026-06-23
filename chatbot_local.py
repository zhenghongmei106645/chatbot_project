"""
智能聊天机器人核心模块
基于 GPT-2 中文模型实现对话生成
"""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import jieba

# 模型配置
MODEL_NAME = "uer/gpt2-chinese-cluecorpussmall"
MAX_LENGTH = 100
TEMPERATURE = 0.8
TOP_P = 0.9

# 知识库配置
KNOWLEDGE_BASE = {
    "图书馆": "图书馆开放时间为周一至周日8:00-22:00，位于主楼A区。",
    "食堂": "学校有三个食堂：东食堂、西食堂和清真食堂，营业时间6:30-20:00。",
    "课程": "可以在教务系统查询课程表，网址是 jwc.university.edu.cn",
    "考试": "期末考试安排会在考前两周公布，请关注教务处通知。",
    "宿舍": "宿舍门禁时间为23:00，请注意按时归寝。",
}


class ChatBot:
    def __init__(self):
        """初始化聊天机器人"""
        print("正在加载 GPT-2 中文模型...")
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        print(f"使用设备: {self.device}")

        print("下载/加载分词器...")
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)

        print("下载/加载模型... (首次运行约需5分钟)")
        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            trust_remote_code=True
        )
        self.model.to(self.device)
        self.model.eval()
        self.history = []
        print("模型加载完成!")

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

        # 使用 GPT-2 模型生成
        try:
            inputs = self.tokenizer(user_input, return_tensors="pt").to(self.device)

            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=MAX_LENGTH,
                    temperature=TEMPERATURE,
                    top_p=TOP_P,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )

            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            # 去掉输入部分，只返回生成的内容
            response = response[len(self.tokenizer.decode(inputs.input_ids[0], skip_special_tokens=True)):]

            if not response or len(response.strip()) < 2:
                response = "我理解你的意思，但需要更多信息才能更好地回答你。"

            return response.strip()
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