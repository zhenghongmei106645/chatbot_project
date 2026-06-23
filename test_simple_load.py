"""
测试使用最简单的方式加载模型
避免使用 device_map 和量化
"""
import torch
import os
from transformers import AutoModelForCausalLM, AutoTokenizer

os.environ['MODELSCOPE_CACHE'] = 'D:/ai_models_cache/modelscope'
os.environ['HF_HOME'] = 'D:/ai_models_cache/huggingface'
os.environ['HF_HUB_OFFLINE'] = '1'

MODEL_PATH = "D:/ai_models_cache/modelscope/models/Qwen/Qwen2___5-7B-Instruct"

print("=" * 60)
print("测试千问模型 - 最简单方式")
print("=" * 60)

print("\n加载 tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    local_files_only=True
)
print("[OK] Tokenizer 加载成功")

print("\n加载模型（CPU，不使用 device_map）...")
try:
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_PATH,
        trust_remote_code=True,
        local_files_only=True,
        low_cpu_mem_usage=True,
        use_safetensors=True
    )
    print("[OK] 模型加载成功！")
    print(f"模型设备: {next(model.parameters()).device}")
    print(f"模型数据类型: {next(model.parameters()).dtype}")

    print("\n测试简单推理...")
    messages = [{"role": "user", "content": "你好"}]
    text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer([text], return_tensors="pt")

    with torch.no_grad():
        outputs = model.generate(
            inputs.input_ids,
            max_new_tokens=20,
            do_sample=False
        )

    response = tokenizer.decode(outputs[0][len(inputs.input_ids[0]):], skip_special_tokens=True)
    print(f"回答: {response}")
    print("\n[OK] 测试完成！")

except Exception as e:
    print(f"\n[ERROR] 加载失败: {e}")
    import traceback
    traceback.print_exc()
