"""
逐步诊断哪个环节导致段错误
"""
import sys

print("Step 1: 导入 os")
import os
print("[OK]")

print("Step 2: 设置环境变量")
os.environ['MODELSCOPE_CACHE'] = 'D:/ai_models_cache/modelscope'
os.environ['HF_HOME'] = 'D:/ai_models_cache/huggingface'
os.environ['HF_HUB_OFFLINE'] = '1'
print("[OK]")

print("Step 3: 导入 torch")
import torch
print(f"[OK] PyTorch {torch.__version__}")

print("Step 4: 导入 transformers")
import transformers
print(f"[OK] Transformers {transformers.__version__}")

print("Step 5: 导入 AutoTokenizer")
from transformers import AutoTokenizer
print("[OK]")

print("Step 6: 导入 AutoModelForCausalLM")
sys.stdout.flush()
from transformers import AutoModelForCausalLM
print("[OK]")

print("\nStep 7: 加载 tokenizer")
sys.stdout.flush()
MODEL_PATH = "D:/ai_models_cache/modelscope/models/Qwen/Qwen2___5-7B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    local_files_only=True
)
print("[OK]")

print("\n所有导入和 tokenizer 加载成功！")
print("问题应该出在模型权重加载环节")
