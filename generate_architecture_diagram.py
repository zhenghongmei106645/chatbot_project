from PIL import Image, ImageDraw, ImageFont


W, H = 3200, 2000
S = 2


def font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\simsun.ttc",
        r"C:\Windows\Fonts\arial.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


TITLE = font(66, True)
SUBTITLE = font(34)
LAYER_TITLE = font(43, True)
BOX_TITLE = font(38, True)
BOX_TEXT = font(29)
SMALL = font(26)
NOTE = font(28)

COLORS = {
    "bg": "#ffffff",
    "text": "#111827",
    "sub": "#4b5563",
    "line": "#374151",
    "layer": "#f9fafb",
    "client": "#f8fbff",
    "server": "#fffaf2",
    "border": "#d1d5db",
    "main": "#eff6ff",
    "logic": "#f0fdf4",
    "data": "#fff7ed",
    "api": "#faf5ff",
    "result": "#f3f4f6",
    "blue": "#2563eb",
    "green": "#16a34a",
    "orange": "#ea580c",
    "purple": "#a855f7",
    "gray": "#6b7280",
}


img = Image.new("RGB", (W, H), COLORS["bg"])
d = ImageDraw.Draw(img)


def rect(x1, y1, x2, y2, fill, outline="#9ca3af", width=4, radius=20):
    d.rounded_rectangle((x1, y1, x2, y2), radius=radius, fill=fill, outline=outline, width=width)


def center_text(x, y, lines, title=False, fill=COLORS["text"], spacing=12):
    if isinstance(lines, str):
        lines = [lines]
    total = 0
    sizes = []
    for i, line in enumerate(lines):
        f = BOX_TITLE if i == 0 and title else BOX_TEXT
        bbox = d.textbbox((0, 0), line, font=f)
        sizes.append((f, bbox[2] - bbox[0], bbox[3] - bbox[1]))
        total += bbox[3] - bbox[1]
    total += spacing * (len(lines) - 1)
    cy = y - total / 2
    for line, (f, tw, th) in zip(lines, sizes):
        d.text((x - tw / 2, cy), line, font=f, fill=fill)
        cy += th + spacing


def label(x, y, text, fill=COLORS["sub"]):
    bbox = d.textbbox((0, 0), text, font=SMALL)
    d.text((x - (bbox[2] - bbox[0]) / 2, y), text, font=SMALL, fill=fill)


def arrow(points, color=COLORS["line"], width=5, dashed=False):
    if dashed:
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            dash_line(x1, y1, x2, y2, color, width)
    else:
        d.line(points, fill=color, width=width, joint="curve")
    x1, y1 = points[-2]
    x2, y2 = points[-1]
    draw_arrowhead(x1, y1, x2, y2, color)


def dash_line(x1, y1, x2, y2, color, width):
    import math

    length = math.hypot(x2 - x1, y2 - y1)
    if length == 0:
        return
    dx, dy = (x2 - x1) / length, (y2 - y1) / length
    step, gap = 22, 15
    pos = 0
    while pos < length:
        end = min(pos + step, length)
        d.line((x1 + dx * pos, y1 + dy * pos, x1 + dx * end, y1 + dy * end), fill=color, width=width)
        pos += step + gap


def draw_arrowhead(x1, y1, x2, y2, color):
    import math

    angle = math.atan2(y2 - y1, x2 - x1)
    size = 24
    spread = math.radians(28)
    p1 = (x2, y2)
    p2 = (x2 - size * math.cos(angle - spread), y2 - size * math.sin(angle - spread))
    p3 = (x2 - size * math.cos(angle + spread), y2 - size * math.sin(angle + spread))
    d.polygon((p1, p2, p3), fill=color)


# Title
title = "智能校园助手聊天系统总体架构图"
b = d.textbbox((0, 0), title, font=TITLE)
d.text(((W - (b[2] - b[0])) / 2, 72), title, font=TITLE, fill=COLORS["text"])
subtitle = "基于 Gradio、知识库检索、MyMemoryTranslator 与远程 vLLM/Qwen3-14B 推理服务的客户端-服务器架构"
b = d.textbbox((0, 0), subtitle, font=SUBTITLE)
d.text(((W - (b[2] - b[0])) / 2, 148), subtitle, font=SUBTITLE, fill=COLORS["sub"])

# Layers
rect(120, 250, 3080, 550, COLORS["layer"], COLORS["border"], 4, 26)
d.text((180, 310), "表示层", font=LAYER_TITLE, fill=COLORS["text"])
rect(370, 300, 810, 470, "#ffffff")
center_text(590, 385, ["用户", "浏览器访问系统"], True)
rect(1000, 284, 1720, 494, COLORS["main"], "#3b82f6")
center_text(1360, 389, ["Gradio Web界面", "app.py", "智能对话 / 中英翻译 / 系统信息"], True)
rect(1980, 300, 2480, 470, COLORS["result"], COLORS["gray"])
center_text(2230, 385, ["结果展示", "聊天记录与翻译结果"], True)

rect(120, 610, 3080, 990, COLORS["client"], "#bfdbfe", 4, 26)
d.text((180, 670), "应用层", font=LAYER_TITLE, fill=COLORS["text"])
rect(320, 710, 840, 900, COLORS["main"], "#3b82f6")
center_text(580, 805, ["输入路由", "chat_interface()", "判断翻译命令或普通对话"], True)
rect(1040, 710, 1540, 900, "#ffffff")
center_text(1290, 805, ["翻译界面处理", "translate_interface()", "选择中文到英文或英文到中文"], True)
rect(1760, 710, 2280, 900, "#ffffff")
center_text(2020, 805, ["会话管理", "history 记录上下文", "clear_history() 清空对话"], True)
rect(2450, 710, 2910, 900, "#ffffff")
center_text(2680, 805, ["系统说明页", "技术栈与功能说明"], True)

rect(120, 1050, 3080, 1520, COLORS["client"], "#bfdbfe", 4, 26)
d.text((180, 1110), "业务层", font=LAYER_TITLE, fill=COLORS["text"])
rect(280, 1160, 770, 1380, COLORS["logic"], "#22c55e")
center_text(525, 1270, ["远程对话模块", "ChatBotRemote", "chatbot_remote.py"], True)
rect(880, 1160, 1370, 1380, COLORS["logic"], "#22c55e")
center_text(1125, 1270, ["知识库检索", "Jieba 分词 + 关键词匹配", "优先返回校园固定答案"], True)
rect(1480, 1160, 1970, 1380, COLORS["api"], COLORS["purple"])
center_text(1725, 1270, ["Qwen API客户端", "QwenClient", "qwen_client.py / requests"], True)
rect(2080, 1160, 2570, 1380, COLORS["logic"], "#22c55e")
center_text(2325, 1270, ["翻译模块", "TranslatorModule", "语言检测与双向翻译"], True)
rect(2660, 1160, 2960, 1380, COLORS["result"], COLORS["gray"])
center_text(2810, 1270, ["后处理", "去除 think 标签", "封装返回文本"], True)

rect(120, 1580, 3080, 1870, COLORS["server"], "#fed7aa", 4, 26)
d.text((180, 1640), "数据层 / 服务层", font=LAYER_TITLE, fill=COLORS["text"])
rect(340, 1670, 880, 1810, COLORS["data"], "#f97316")
center_text(610, 1740, ["校园知识库", "config.KNOWLEDGE_BASE"], True)
rect(1130, 1670, 1670, 1810, COLORS["api"], COLORS["purple"])
center_text(1400, 1740, ["vLLM 推理服务", "OpenAI兼容 REST API :8000"], True)
rect(1860, 1670, 2360, 1810, COLORS["api"], COLORS["purple"])
center_text(2110, 1740, ["Qwen3-14B 模型", "GPU服务器部署"], True)
rect(2570, 1670, 3010, 1810, COLORS["data"], "#f97316")
center_text(2790, 1740, ["外部翻译API", "MyMemoryTranslator"], True)

# Arrows
arrow([(810, 385), (1000, 385)])
label(905, 345, "访问")
arrow([(1720, 385), (1980, 385)])
label(1850, 345, "显示")
arrow([(1360, 494), (1360, 610), (580, 610), (580, 710)], COLORS["blue"])
arrow([(1360, 494), (1360, 710)], COLORS["blue"])
arrow([(1360, 494), (1360, 610), (2020, 610), (2020, 710)], COLORS["blue"])
arrow([(1720, 494), (1720, 610), (2680, 610), (2680, 710)], COLORS["gray"], dashed=True)

arrow([(580, 900), (525, 1160)], COLORS["green"])
label(650, 1015, "普通对话")
arrow([(580, 900), (580, 970), (2325, 970), (2325, 1160)], COLORS["orange"])
label(1990, 940, "翻译命令")
arrow([(1290, 900), (2325, 1160)], COLORS["orange"])
arrow([(770, 1270), (880, 1270)], COLORS["green"])
label(825, 1220, "检索")
arrow([(1125, 1380), (1125, 1470), (610, 1470), (610, 1670)], COLORS["green"])
arrow([(1370, 1270), (1480, 1270)], COLORS["blue"])
label(1425, 1220, "未命中")
arrow([(1970, 1270), (2080, 1270)], COLORS["gray"], dashed=True)
arrow([(2570, 1270), (2660, 1270)], COLORS["orange"])
arrow([(2325, 1380), (2325, 1470), (2790, 1470), (2790, 1670)], COLORS["orange"])
label(2500, 1435, "翻译请求")
arrow([(1725, 1380), (1725, 1520), (1400, 1520), (1400, 1670)], COLORS["blue"])
label(1510, 1550, "HTTP POST /v1/chat/completions")
arrow([(1670, 1740), (1860, 1740)], COLORS["blue"])
arrow([(2110, 1670), (2110, 1580), (1725, 1580), (1725, 1380)], COLORS["gray"], dashed=True)
arrow([(2810, 1160), (2810, 1040), (2230, 1040), (2230, 470)])
arrow([(2230, 470), (2230, 550), (1360, 550), (1360, 494)], COLORS["gray"], dashed=True)

note = "说明：系统优先执行规则路由与知识库检索；当校园知识库未命中时，通过 QwenClient 调用远程 vLLM/Qwen3-14B 服务生成回复。"
d.text((180, 1920), note, font=NOTE, fill=COLORS["text"])

img = img.resize((1600, 1000), Image.Resampling.LANCZOS)
img.save("系统总体架构图.png", "PNG", optimize=True)
print("generated: 系统总体架构图.png")
