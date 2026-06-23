"""
智能聊天机器人 Web 应用
使用 Gradio 构建交互界面
"""
import gradio as gr
from chatbot_remote import ChatBotRemote  # 使用远程调用版本
from translator import TranslatorModule
import time

# 初始化组件
print("初始化聊天机器人...")
chatbot = ChatBotRemote()  # 使用远程调用版本
translator = TranslatorModule()

def chat_interface(message, history):
    """聊天界面处理函数"""
    if not message.strip():
        return history, ""

    # 检查是否是翻译请求
    if message.startswith("/翻译 ") or message.startswith("/translate "):
        text_to_translate = message.split(" ", 1)[1] if len(message.split(" ", 1)) > 1 else ""
        if text_to_translate:
            response = translator.translate(text_to_translate)
        else:
            response = "请在命令后输入要翻译的文本，例如：/翻译 Hello World"
    else:
        # 普通对话
        response = chatbot.chat(message)

    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": response})
    return history, ""

def translate_interface(text, direction):
    """翻译界面处理函数"""
    if not text.strip():
        return "请输入要翻译的文本"

    if direction == "中文→英文":
        result = translator.translate_to_english(text)
    else:
        result = translator.translate_to_chinese(text)

    return result

def clear_chat():
    """清空聊天记录"""
    chatbot.clear_history()
    return [], ""

# 创建 Gradio 界面
with gr.Blocks(title="智能校园助手聊天系统") as demo:
    gr.Markdown(
        """
        # 🤖 智能校园助手聊天系统
        ### 基于阿里千问3-14B的中文对话系统 + 中英文翻译功能

        **功能特点：**
        - 💬 智能对话：基于深度学习的自然对话（远程 API 调用）
        - 📚 知识问答：校园信息查询（图书馆、食堂、课程等）
        - 🌏 中英翻译：支持中英文互译

        **使用方法：**
        - 直接输入问题进行对话
        - 输入 `/翻译 文本` 进行快速翻译
        - 或使用下方翻译标签页
        """
    )

    with gr.Tabs():
        # 聊天标签页
        with gr.Tab("💬 智能对话"):
            chatbot_ui = gr.Chatbot(
                label="对话窗口",
                height=400,
            )

            with gr.Row():
                msg_input = gr.Textbox(
                    label="输入消息",
                    placeholder="输入你的问题或 /翻译 文本...",
                    scale=4,
                )
                send_btn = gr.Button("发送", variant="primary", scale=1)

            with gr.Row():
                clear_btn = gr.Button("清空对话")

            gr.Examples(
                examples=[
                    "你好，请介绍一下自己",
                    "图书馆开放时间是什么时候？",
                    "食堂在哪里？",
                    "如何查询课程表？",
                    "/翻译 Hello, how are you?",
                    "/翻译 人工智能正在改变世界",
                ],
                inputs=msg_input,
                label="示例问题"
            )

            # 事件绑定
            msg_input.submit(chat_interface, [msg_input, chatbot_ui], [chatbot_ui, msg_input])
            send_btn.click(chat_interface, [msg_input, chatbot_ui], [chatbot_ui, msg_input])
            clear_btn.click(clear_chat, None, [chatbot_ui, msg_input])

        # 翻译标签页
        with gr.Tab("🌏 中英翻译"):
            gr.Markdown("### 专业翻译功能")

            with gr.Row():
                with gr.Column():
                    translate_input = gr.Textbox(
                        label="输入文本",
                        placeholder="请输入要翻译的文本...",
                        lines=5,
                    )
                    translate_direction = gr.Radio(
                        choices=["中文→英文", "英文→中文"],
                        value="中文→英文",
                        label="翻译方向"
                    )
                    translate_btn = gr.Button("翻译", variant="primary")

                with gr.Column():
                    translate_output = gr.Textbox(
                        label="翻译结果",
                        lines=5,
                    )

            gr.Examples(
                examples=[
                    ["人工智能是计算机科学的一个分支", "中文→英文"],
                    ["Machine learning is a subset of AI", "英文→中文"],
                    ["自然语言处理技术发展迅速", "中文→英文"],
                ],
                inputs=[translate_input, translate_direction],
                label="翻译示例"
            )

            translate_btn.click(
                translate_interface,
                [translate_input, translate_direction],
                translate_output
            )

        # 系统信息标签页
        with gr.Tab("ℹ️ 系统信息"):
            gr.Markdown(
                """
                ## 系统架构

                ### 核心技术栈
                - **深度学习框架**: PyTorch + vLLM
                - **预训练模型**: Qwen3-14B (远程调用)
                - **模型部署**: vLLM 高性能推理引擎
                - **分词工具**: Jieba
                - **翻译引擎**: Google Translate API
                - **Web框架**: Gradio

                ### 系统模块
                1. **对话生成模块** (chatbot.py)
                   - 基于Transformer的GPT-2模型
                   - 知识库检索系统
                   - 上下文理解与生成

                2. **翻译模块** (translator.py)
                   - 自动语言检测
                   - 中英文互译
                   - 批量翻译支持

                3. **Web界面** (app.py)
                   - 响应式设计
                   - 多标签页交互
                   - 实时对话展示

                ### 算法原理
                - **意图识别**: 基于关键词匹配和语义理解
                - **对话生成**: GPT-2自回归语言模型
                - **知识检索**: 倒排索引 + 相似度匹配

                ---
                **开发者**: NLP课程项目
                **版本**: v1.0
                **更新时间**: 2026-06
                """
            )

if __name__ == "__main__":
    print("\n" + "="*50)
    print("智能校园助手聊天系统启动中...")
    print("="*50 + "\n")
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        show_error=True,
        theme=gr.themes.Soft(),
    )
