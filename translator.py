"""
翻译模块
支持中英文互译
"""
from deep_translator import MyMemoryTranslator
import re

class TranslatorModule:
    def __init__(self):
        """初始化翻译器"""
        pass

    def detect_language(self, text):
        """简单检测语言（检测是否包含中文字符）"""
        if re.search(r'[一-鿿]', text):
            return 'chinese simplified'
        return 'english'

    def translate(self, text, dest='en'):
        """
        翻译文本
        dest: 目标语言 ('english' 英文, 'chinese simplified' 中文)
        """
        try:
            # 检测源语言
            source_lang = self.detect_language(text)

            # 如果是中文，翻译成英文
            if source_lang == 'chinese simplified':
                result = MyMemoryTranslator(source='chinese simplified', target='english').translate(text)
                return f"🇨🇳→🇺🇸 翻译结果：\n{result}"
            # 如果是英文，翻译成中文
            else:
                result = MyMemoryTranslator(source='english', target='chinese simplified').translate(text)
                return f"🇺🇸→🇨🇳 翻译结果：\n{result}"
        except Exception as e:
            return f"翻译失败：{str(e)}\n提示：请检查网络连接或尝试其他文本。"

    def translate_to_english(self, text):
        """翻译为英文"""
        try:
            result = MyMemoryTranslator(source='chinese simplified', target='english').translate(text)
            return result
        except Exception as e:
            return text

    def translate_to_chinese(self, text):
        """翻译为中文"""
        try:
            result = MyMemoryTranslator(source='english', target='chinese simplified').translate(text)
            return result
        except Exception as e:
            return text
