# Qwen 模型加载问题排查报告

## 问题现象
在 Windows 11 + RTX 2060 6GB 环境中，使用 transformers 加载 Qwen2.5-7B-Instruct 模型时，
反复出现段错误（Segmentation fault, exit code 139）。

## 已验证的正常组件
- ✅ PyTorch 2.7.1+cu118 正常工作
- ✅ CUDA 11.8 正常识别
- ✅ Transformers 5.11.0 可以导入
- ✅ Tokenizer 加载正常
- ✅ 模型配置文件读取正常
- ✅ Safetensors 文件本身完整且可读取
- ✅ bitsandbytes 0.49.2 已安装

## 问题定位
问题出现在模型权重加载阶段，具体是 `AutoModelForCausalLM.from_pretrained()` 调用时。
尝试过的所有方式均失败：
- 4-bit 量化 + CPU offload → 段错误
- 8-bit 量化 + CPU offload → 段错误  
- FP16 直接加载到 GPU → 段错误
- CPU 加载 → 段错误

## 可能的原因
1. **PyTorch 2.7.1 在 Windows 上的已知 bug**：该版本可能在加载大型模型时有内存管理问题
2. **bitsandbytes 在 Windows 上的兼容性**：该库主要为 Linux 优化
3. **Windows 内存映射限制**：大型 safetensors 文件的内存映射在 Windows 上可能有问题
4. **库版本冲突**：transformers 5.11.0 + PyTorch 2.7.1 的组合可能不稳定

## 建议的解决方案

### 方案 1：降级 PyTorch（推荐）
```bash
pip uninstall torch torchvision torchaudio
pip install torch==2.1.0+cu118 torchvision==0.16.0+cu118 torchaudio==2.1.0+cu118 --index-url https://download.pytorch.org/whl/cu118
```
PyTorch 2.1.0 在 Windows 上更稳定

### 方案 2：使用 llama.cpp + GGUF 格式
```bash
pip install llama-cpp-python
```
然后下载 GGUF 格式的 Qwen 模型（量化版本，更省显存）

### 方案 3：使用 Ollama
- 下载 Ollama for Windows
- 运行 `ollama run qwen2.5:7b`
- 通过 API 调用（最简单，最稳定）

### 方案 4：降级 transformers
```bash
pip install transformers==4.36.2
```
使用更稳定的旧版本

### 方案 5：使用 WSL2 + Linux
在 WSL2 中安装 Linux 环境，避免 Windows 特有的问题

## 下一步操作
请选择你想尝试的方案，我来帮你实施。我推荐先尝试方案 1 或方案 3。
