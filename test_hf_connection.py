"""
测试 Hugging Face 连接
"""
import requests
import time
import sys
import io

# 设置 UTF-8 输出
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 60)
print("测试 Hugging Face 连接")
print("=" * 60)

# 测试主站
print("\n[1/4] 测试 huggingface.co 主站...")
try:
    start = time.time()
    response = requests.get("https://huggingface.co", timeout=10)
    elapsed = time.time() - start
    if response.status_code == 200:
        print(f"✅ 主站可访问 (耗时: {elapsed:.2f}秒, 状态码: {response.status_code})")
    else:
        print(f"⚠️  主站返回异常状态码: {response.status_code}")
except requests.exceptions.Timeout:
    print("❌ 连接超时（10秒）")
except requests.exceptions.ConnectionError:
    print("❌ 连接失败，可能需要使用镜像")
except Exception as e:
    print(f"❌ 错误: {e}")

# 测试 API
print("\n[2/4] 测试 Hugging Face API...")
try:
    start = time.time()
    response = requests.get("https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct", timeout=10)
    elapsed = time.time() - start
    if response.status_code == 200:
        print(f"✅ API 可访问 (耗时: {elapsed:.2f}秒)")
        model_info = response.json()
        print(f"   模型ID: {model_info.get('modelId', 'N/A')}")
        print(f"   下载量: {model_info.get('downloads', 'N/A')}")
    else:
        print(f"⚠️  API 返回状态码: {response.status_code}")
except requests.exceptions.Timeout:
    print("❌ API 连接超时")
except requests.exceptions.ConnectionError:
    print("❌ API 连接失败")
except Exception as e:
    print(f"❌ 错误: {e}")

# 测试文件下载
print("\n[3/4] 测试文件下载速度（下载小文件）...")
try:
    start = time.time()
    # 下载一个很小的配置文件测试速度
    response = requests.get(
        "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/resolve/main/config.json",
        timeout=15,
        stream=True
    )
    content = b""
    for chunk in response.iter_content(chunk_size=8192):
        content += chunk
    elapsed = time.time() - start
    size_kb = len(content) / 1024
    speed = size_kb / elapsed if elapsed > 0 else 0
    print(f"✅ 下载成功 (大小: {size_kb:.1f}KB, 耗时: {elapsed:.2f}秒, 速度: {speed:.1f}KB/s)")
    if speed < 10:
        print("⚠️  下载速度较慢，建议使用国内镜像")
except requests.exceptions.Timeout:
    print("❌ 下载超时")
except Exception as e:
    print(f"❌ 下载失败: {e}")

# 测试国内镜像
print("\n[4/4] 测试国内镜像 hf-mirror.com...")
try:
    start = time.time()
    response = requests.get("https://hf-mirror.com", timeout=10)
    elapsed = time.time() - start
    if response.status_code == 200:
        print(f"✅ 镜像站可访问 (耗时: {elapsed:.2f}秒)")
    else:
        print(f"⚠️  镜像站状态码: {response.status_code}")
except Exception as e:
    print(f"❌ 镜像站连接失败: {e}")

print("\n" + "=" * 60)
print("测试完成！")
print("\n建议：")
print("- 如果主站速度慢，设置环境变量: set HF_ENDPOINT=https://hf-mirror.com")
print("- 如果主站完全无法访问，必须使用镜像")
print("=" * 60)
