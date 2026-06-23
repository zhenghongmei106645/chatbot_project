"""
测试千问模型是否能正常加载和对话
使用简单的CPU加载方式测试模型是否正常
"""
import torch
import os
from transformers import AutoModelForCausalLM, AutoTokenizer

# 设置缓存目录到D盘（C盘已满）
os.environ['MODELSCOPE_CACHE'] = 'D:/ai_models_cache/modelscope'
os.environ['HF_HOME'] = 'D:/ai_models_cache/huggingface'
os.environ['HF_HUB_OFFLINE'] = '1'  # 强制离线模式

print("=" * 60)
print("测试千问模型")
print("=" * 60)

# 使用本地已下载的模型（从 ModelScope 下载的）
MODEL_PATH = "D:/ai_models_cache/modelscope/models/Qwen/Qwen2___5-7B-Instruct"

print("\n[1/3] 正在从本地加载模型（测试模式 - CPU）...")
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"可用设备: {device}")
print(f"模型路径: {MODEL_PATH}")
print("先在CPU上测试基本功能...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    local_files_only=True
)

# 简单加载到CPU测试
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    local_files_only=True,
    device_map="cpu",
    low_cpu_mem_usage=True
)
model.eval()

print("\n[OK] 模型加载成功！")

print("\n[2/3] 测试对话生成...")
messages = [
    {"role": "system", "content": "你是一个友好的校园智能助手。"},
    {"role": "user", "content": "你好，请介绍一下自己"}
]

text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

model_inputs = tokenizer([text], return_tensors="pt").to(device)

with torch.no_grad():
    generated_ids = model.generate(
        model_inputs.input_ids,
        max_new_tokens=100,
        temperature=0.7,
        top_p=0.8,
        do_sample=True,
    )

generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

print("\n问题: 你好，请介绍一下自己")
print(f"回答: {response}")

print("\n[3/3] 测试第二个问题...")
messages = [
    {"role": "system", "content": "你是一个友好的校园智能助手。"},
    {"role": "user", "content": "图书馆在哪里？"}
]

text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
model_inputs = tokenizer([text], return_tensors="pt").to(device)

with torch.no_grad():
    generated_ids = model.generate(
        model_inputs.input_ids,
        max_new_tokens=100,
        temperature=0.7,
        top_p=0.8,
        do_sample=True,
    )

generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

print("\n问题: 图书馆在哪里？")
print(f"回答: {response}")

print("\n" + "=" * 60)
print("[OK] 测试完成！千问模型工作正常，可以启动完整应用了。")
print("=" * 60)
