"""
测试 tokenizer 和配置是否正常
"""
import os
from transformers import AutoTokenizer, AutoConfig

# 设置缓存目录
os.environ['MODELSCOPE_CACHE'] = 'D:/ai_models_cache/modelscope'
os.environ['HF_HOME'] = 'D:/ai_models_cache/huggingface'
os.environ['HF_HUB_OFFLINE'] = '1'

MODEL_PATH = "D:/ai_models_cache/modelscope/models/Qwen/Qwen2___5-7B-Instruct"

print("测试 tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    local_files_only=True
)
print(f"[OK] Tokenizer 加载成功，vocab size: {tokenizer.vocab_size}")

print("\n测试配置文件...")
config = AutoConfig.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    local_files_only=True
)
print(f"[OK] Config 加载成功")
print(f"  - Model type: {config.model_type}")
print(f"  - Hidden size: {config.hidden_size}")
print(f"  - Num layers: {config.num_hidden_layers}")
print(f"  - Vocab size: {config.vocab_size}")

print("\n测试 tokenizer 编解码...")
text = "你好，这是一个测试。"
encoded = tokenizer.encode(text)
decoded = tokenizer.decode(encoded)
print(f"原文: {text}")
print(f"编码: {encoded}")
print(f"解码: {decoded}")
print("\n[OK] 所有基础测试通过！")
