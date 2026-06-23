"""
测试脚本
用于测试各个模块功能
"""
from chatbot import ChatBot
from translator import TranslatorModule

def test_chatbot():
    """测试聊天机器人"""
    print("\n" + "="*50)
    print("测试聊天机器人模块")
    print("="*50)

    bot = ChatBot()

    test_queries = [
        "你好",
        "图书馆在哪里？",
        "食堂开放时间",
        "人工智能是什么",
    ]

    for query in test_queries:
        print(f"\n用户: {query}")
        response = bot.chat(query)
        print(f"机器人: {response}")

def test_translator():
    """测试翻译模块"""
    print("\n" + "="*50)
    print("测试翻译模块")
    print("="*50)

    translator = TranslatorModule()

    test_texts = [
        ("Hello, how are you?", "英文→中文"),
        ("人工智能正在改变世界", "中文→英文"),
        ("Natural language processing", "英文→中文"),
    ]

    for text, direction in test_texts:
        print(f"\n原文 ({direction}): {text}")
        result = translator.translate(text)
        print(f"译文: {result}")

if __name__ == "__main__":
    print("开始测试...")

    # 测试翻译（不需要下载大模型）
    test_translator()

    # 测试聊天机器人（需要下载模型）
    # test_chatbot()

    print("\n测试完成！")
