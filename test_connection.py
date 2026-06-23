"""
测试 Qwen 远程连接
检查服务器是否可访问
"""
import requests

def test_connection():
    """测试连接"""
    host = "172.24.2.19"
    port = 8000
    base_url = f"http://{host}:{port}"

    print("="*50)
    print(f"测试连接到: {base_url}")
    print("="*50)

    # 测试健康检查接口
    try:
        print("\n[1] 测试健康检查接口...")
        resp = requests.get(f"{base_url}/health", timeout=5)
        print(f"    状态码: {resp.status_code}")
        if resp.status_code == 200:
            print("    [OK] 健康检查通过")
        else:
            print(f"    [WARN] 状态码异常: {resp.status_code}")
    except requests.exceptions.ConnectTimeout:
        print("    [ERROR] 连接超时，服务器可能未启动或网络不通")
        return False
    except requests.exceptions.ConnectionError as e:
        print(f"    [ERROR] 连接错误: {e}")
        return False
    except Exception as e:
        print(f"    [ERROR] 未知错误: {e}")
        return False

    # 测试模型列表接口
    try:
        print("\n[2] 测试模型列表接口...")
        resp = requests.get(f"{base_url}/v1/models", timeout=10)
        if resp.status_code == 200:
            models = resp.json().get("data", [])
            print(f"    [OK] 可用模型数: {len(models)}")
            for model in models:
                print(f"         - {model.get('id', 'unknown')}")
        else:
            print(f"    [WARN] 状态码: {resp.status_code}")
    except Exception as e:
        print(f"    [ERROR] 获取模型列表失败: {e}")

    # 测试简单对话
    try:
        print("\n[3] 测试简单对话...")
        payload = {
            "model": "qwen3-14b",
            "messages": [{"role": "user", "content": "你好"}],
            "max_tokens": 50,
            "temperature": 0.7
        }
        resp = requests.post(
            f"{base_url}/v1/chat/completions",
            json=payload,
            timeout=30
        )
        if resp.status_code == 200:
            data = resp.json()
            reply = data["choices"][0]["message"]["content"]
            print(f"    [OK] 对话测试成功")
            print(f"    回复: {reply}")
        else:
            print(f"    [ERROR] 状态码: {resp.status_code}")
            print(f"    响应: {resp.text}")
    except Exception as e:
        print(f"    [ERROR] 对话测试失败: {e}")

    print("\n" + "="*50)
    print("[OK] 连接测试完成")
    print("="*50)
    return True

if __name__ == "__main__":
    try:
        test_connection()
    except KeyboardInterrupt:
        print("\n\n[INFO] 用户中断")
