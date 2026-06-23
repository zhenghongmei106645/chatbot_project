"""
诊断 Qwen 服务器连接问题
"""
import socket
import sys

def check_port(host, port, timeout=5):
    """检查端口是否开放"""
    print(f"\n[检查] 测试 TCP 连接到 {host}:{port} ...")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()

        if result == 0:
            print(f"  [OK] 端口 {port} 开放")
            return True
        else:
            print(f"  [ERROR] 端口 {port} 无法访问 (错误码: {result})")
            return False
    except socket.timeout:
        print(f"  [ERROR] 连接超时")
        return False
    except socket.gaierror as e:
        print(f"  [ERROR] 域名解析失败: {e}")
        return False
    except Exception as e:
        print(f"  [ERROR] 未知错误: {e}")
        return False

def check_http_endpoint(host, port):
    """检查 HTTP 端点"""
    print(f"\n[检查] 测试 HTTP 健康检查接口...")
    try:
        import requests
        url = f"http://{host}:{port}/health"
        print(f"  请求: {url}")

        # 禁用代理
        proxies = {
            'http': None,
            'https': None,
        }

        resp = requests.get(url, timeout=10, proxies=proxies)
        print(f"  [OK] 状态码: {resp.status_code}")
        print(f"  响应: {resp.text[:200]}")
        return True
    except requests.exceptions.ConnectTimeout:
        print(f"  [ERROR] HTTP 请求超时")
        return False
    except requests.exceptions.ConnectionError as e:
        print(f"  [ERROR] HTTP 连接错误: {e}")
        return False
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def main():
    print("="*60)
    print("Qwen 服务器连接诊断工具")
    print("="*60)

    # 从配置读取
    try:
        from config import QWEN_API_HOST, QWEN_API_PORT
        host = QWEN_API_HOST
        port = QWEN_API_PORT
    except ImportError:
        host = "172.24.2.19"
        port = 8000

    print(f"\n目标服务器: {host}:{port}")
    print(f"  (可在 config.py 中修改 QWEN_API_HOST 和 QWEN_API_PORT)")

    # 1. Ping 测试
    print(f"\n[检查] 测试网络连通性 (ping)...")
    import subprocess
    try:
        result = subprocess.run(
            ['ping', '-n', '2', host],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print(f"  [OK] 主机可达")
        else:
            print(f"  [WARN] Ping 失败")
            print(f"  {result.stdout}")
    except Exception as e:
        print(f"  [WARN] Ping 测试失败: {e}")

    # 2. TCP 端口测试
    port_open = check_port(host, port)

    # 3. HTTP 端点测试
    if port_open:
        check_http_endpoint(host, port)

    # 总结
    print("\n" + "="*60)
    print("诊断总结")
    print("="*60)

    if port_open:
        print("\n[结果] 端口开放，但可能存在以下问题:")
        print("  1. 服务未正确启动")
        print("  2. 需要特定的请求头或认证")
        print("  3. 防火墙规则限制")
        print("\n[建议] 在服务器上运行:")
        print(f"  ss -tlnp | grep {port}")
        print(f"  curl http://localhost:{port}/health")
    else:
        print("\n[结果] 无法连接到服务器")
        print("\n[可能原因]")
        print(f"  1. 服务未启动或未监听在 0.0.0.0:{port}")
        print(f"  2. 防火墙阻止了端口 {port}")
        print("  3. 服务器地址或端口配置错误")
        print("\n[建议]")
        print("  在服务器上检查:")
        print(f"    netstat -tlnp | grep {port}")
        print(f"    curl http://localhost:{port}/health")
        print("  如果地址错误，修改 config.py:")
        print(f"    QWEN_API_HOST = 'your_server_ip'")
        print(f"    QWEN_API_PORT = your_port")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[INFO] 用户中断")
        sys.exit(1)
