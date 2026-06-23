"""
测试 safetensors 文件是否可以读取
"""
import os
from safetensors import safe_open

MODEL_PATH = "D:/ai_models_cache/modelscope/models/Qwen/Qwen2___5-7B-Instruct"

print("测试读取第一个分片...")
shard_path = os.path.join(MODEL_PATH, "model-00001-of-00004.safetensors")

try:
    with safe_open(shard_path, framework="pt", device="cpu") as f:
        keys = list(f.keys())
        print(f"[OK] 成功打开文件，包含 {len(keys)} 个张量")
        print(f"前5个张量名称: {keys[:5]}")

        # 尝试读取第一个张量的元数据
        if keys:
            tensor = f.get_tensor(keys[0])
            print(f"\n第一个张量 '{keys[0]}':")
            print(f"  - Shape: {tensor.shape}")
            print(f"  - Dtype: {tensor.dtype}")
    print("\n[OK] safetensors 文件读取正常！")
except Exception as e:
    print(f"\n[ERROR] 读取失败: {e}")
    import traceback
    traceback.print_exc()
