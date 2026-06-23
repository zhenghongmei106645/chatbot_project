# 配置文件
import os

# ========== 远程 Qwen 服务配置 ==========
QWEN_API_HOST = os.getenv("QWEN_API_HOST", "localhost")
QWEN_API_PORT = int(os.getenv("QWEN_API_PORT", "8000"))
QWEN_MODEL_NAME = os.getenv("QWEN_MODEL_NAME", "qwen3-14b")
QWEN_TIMEOUT = int(os.getenv("QWEN_TIMEOUT", "120"))
# =====================================

# 模型配置
# ========== 旧模型（效果较差）==========
# MODEL_NAME = "uer/gpt2-chinese-cluecorpussmall"  # 中文GPT-2小模型（117M参数，通用预训练，未微调）
# MAX_LENGTH = 100
# TEMPERATURE = 0.8
# TOP_P = 0.9
# =====================================

# ========== 新模型：阿里千问 ==========
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"  # 阿里千问7B指令微调版（对话能力强）
MAX_LENGTH = 512  # 千问支持更长生成
TEMPERATURE = 0.7  # 对话模型推荐更低温度
TOP_P = 0.8  # nucleus sampling
# =====================================

# 知识库配置
KNOWLEDGE_BASE = {
    "图书馆": "图书馆开放时间为周一至周日8:00-22:00，位于主楼A区。",
    "食堂": "学校有三个食堂：东食堂、西食堂和清真食堂，营业时间6:30-20:00。",
    "课程": "可以在教务系统查询课程表，网址是 jwc.university.edu.cn",
    "考试": "期末考试安排会在考前两周公布，请关注教务处通知。",
    "宿舍": "宿舍门禁时间为23:00，请注意按时归寝。",
}

# 对话模板
CHAT_TEMPLATES = [
    "你好！我是校园智能助手，有什么可以帮你的吗？",
    "很高兴为你服务！",
    "还有其他问题吗？",
]
