"""
测试远程聊天机器人功能
"""
from chatbot_remote import ChatBotRemote

def test_basic_chat():
    """测试基本对话"""
    print("=" * 50)
    print("测试 1: 基本对话")
    print("=" * 50)

    bot = ChatBotRemote()

    test_questions = [
        "你好，请介绍一下你自己",
        "图书馆开放时间是什么时候？",  # 应该触发知识库
        "什么是人工智能？",
    ]

    for q in test_questions:
        print(f"\n👤 用户: {q}")
        response = bot.chat(q)
        print(f"🤖 助手: {response}")

    print("\n✅ 基本对话测试完成")

def test_stream_chat():
    """测试流式对话"""
    print("\n" + "=" * 50)
    print("测试 2: 流式对话")
    print("=" * 50)

    bot = ChatBotRemote()

    question = "用一句话介绍深度学习"
    print(f"\n👤 用户: {question}")
    print(f"🤖 助手: ", end="", flush=True)

    for chunk in bot.chat_stream(question):
        print(chunk, end="", flush=True)

    print("\n\n✅ 流式对话测试完成")

def test_history():
    """测试历史记录"""
    print("\n" + "=" * 50)
    print("测试 3: 对话历史")
    print("=" * 50)

    bot = ChatBotRemote()

    bot.chat("我的名字叫小明")
    bot.chat("今天天气不错")

    print(f"\n对话历史条数: {len(bot.history)}")
    for i, record in enumerate(bot.history, 1):
        print(f"\n第 {i} 轮:")
        print(f"  用户: {record['user']}")
        print(f"  机器人: {record['bot']}")

    bot.clear_history()
    print(f"\n清空后历史条数: {len(bot.history)}")
    print("✅ 历史记录测试完成")

if __name__ == "__main__":
    try:
        test_basic_chat()
        test_stream_chat()
        test_history()

        print("\n" + "=" * 50)
        print("🎉 所有测试通过！")
        print("=" * 50)
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
