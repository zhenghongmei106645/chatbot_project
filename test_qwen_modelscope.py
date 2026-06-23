"""
使用 ModelScope 下载千问模型（国内速度快）
"""
import torch
import sys
import io
import os

# 设置 UTF-8 输出
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 设置缓存目录到D盘（C盘已满）
os.environ['MODELSCOPE_CACHE'] = 'D:/ai_models_cache/modelscope'
os.environ['HF_HOME'] = 'D:/ai_models_cache/huggingface'

print("=" * 60)
print("测试千问模型（使用 ModelScope）")
print("=" * 60)

# 使用 ModelScope 的模型 ID
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"

print("\n[1/3] 正在从 ModelScope 加载模型...")
print("提示: 首次运行会下载约14GB文件，国内速度通常较快")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"使用设备: {device}")

try:
    from modelscope import AutoModelForCausalLM, AutoTokenizer
    print("✅ 使用 ModelScope 加速下载")
except ImportError:
    print("⚠️  ModelScope 未安装，使用 Hugging Face（速度较慢）")
    print("建议运行: pip install modelscope")
    from transformers import AutoModelForCausalLM, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    device_map="auto",
    trust_remote_code=True
)
model.eval()

print("\n✅ 模型加载成功！")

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
print("✅ 测试完成！千问模型工作正常。")
print("=" * 60)
