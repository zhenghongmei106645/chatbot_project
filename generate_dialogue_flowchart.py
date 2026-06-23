from PIL import Image, ImageDraw, ImageFont


W, H = 2000, 2460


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


TITLE = font(46, True)
SUBTITLE = font(24)
NODE_TITLE = font(28, True)
NODE_TEXT = font(22)
SMALL = font(20)
NOTE = font(21)

COLORS = {
    "bg": "#ffffff",
    "text": "#111827",
    "sub": "#4b5563",
    "line": "#374151",
    "blue": "#2563eb",
    "green": "#16a34a",
    "orange": "#ea580c",
    "red": "#dc2626",
    "purple": "#9333ea",
    "gray": "#6b7280",
    "start": "#ecfdf5",
    "process": "#eff6ff",
    "decision": "#fff7ed",
    "external": "#faf5ff",
    "result": "#f3f4f6",
    "error": "#fef2f2",
}


img = Image.new("RGB", (W, H), COLORS["bg"])
d = ImageDraw.Draw(img)


def centered_text(x, y, lines, first_font=NODE_TITLE, rest_font=NODE_TEXT, fill=COLORS["text"], spacing=8):
    if isinstance(lines, str):
        lines = [lines]
    sizes = []
    total = 0
    for i, line in enumerate(lines):
        f = first_font if i == 0 else rest_font
        bbox = d.textbbox((0, 0), line, font=f)
        sizes.append((f, bbox[2] - bbox[0], bbox[3] - bbox[1]))
        total += bbox[3] - bbox[1]
    total += spacing * (len(lines) - 1)
    cy = y - total / 2
    for line, (f, tw, th) in zip(lines, sizes):
        d.text((x - tw / 2, cy), line, font=f, fill=fill)
        cy += th + spacing


def rect(cx, cy, w, h, lines, fill=COLORS["process"], outline=COLORS["blue"], radius=18):
    x1, y1, x2, y2 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rounded_rectangle((x1, y1, x2, y2), radius=radius, fill=fill, outline=outline, width=3)
    centered_text(cx, cy, lines)


def pill(cx, cy, w, h, lines, fill=COLORS["start"], outline=COLORS["green"]):
    x1, y1, x2, y2 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rounded_rectangle((x1, y1, x2, y2), radius=h / 2, fill=fill, outline=outline, width=3)
    centered_text(cx, cy, lines)


def diamond(cx, cy, w, h, lines, fill=COLORS["decision"], outline=COLORS["orange"]):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]
    d.polygon(pts, fill=fill, outline=outline)
    d.line(pts + [pts[0]], fill=outline, width=3)
    centered_text(cx, cy, lines)


def arrow(points, color=COLORS["line"], width=4, dashed=False):
    if dashed:
        for p1, p2 in zip(points, points[1:]):
            dashed_line(*p1, *p2, color, width)
    else:
        d.line(points, fill=color, width=width, joint="curve")
    x1, y1 = points[-2]
    x2, y2 = points[-1]
    arrowhead(x1, y1, x2, y2, color)


def dashed_line(x1, y1, x2, y2, color, width):
    import math

    length = math.hypot(x2 - x1, y2 - y1)
    if length == 0:
        return
    dx, dy = (x2 - x1) / length, (y2 - y1) / length
    pos, dash, gap = 0, 18, 12
    while pos < length:
        end = min(pos + dash, length)
        d.line((x1 + dx * pos, y1 + dy * pos, x1 + dx * end, y1 + dy * end), fill=color, width=width)
        pos += dash + gap


def arrowhead(x1, y1, x2, y2, color):
    import math

    angle = math.atan2(y2 - y1, x2 - x1)
    size = 18
    spread = math.radians(28)
    pts = [
        (x2, y2),
        (x2 - size * math.cos(angle - spread), y2 - size * math.sin(angle - spread)),
        (x2 - size * math.cos(angle + spread), y2 - size * math.sin(angle + spread)),
    ]
    d.polygon(pts, fill=color)


def label(x, y, text, color=COLORS["sub"]):
    bbox = d.textbbox((0, 0), text, font=SMALL)
    pad = 8
    d.rounded_rectangle(
        (x - (bbox[2] - bbox[0]) / 2 - pad, y - 5, x + (bbox[2] - bbox[0]) / 2 + pad, y + bbox[3] - bbox[1] + 5),
        radius=8,
        fill="#ffffff",
    )
    d.text((x - (bbox[2] - bbox[0]) / 2, y), text, font=SMALL, fill=color)


title = "智能校园助手对话处理流程图"
bbox = d.textbbox((0, 0), title, font=TITLE)
d.text(((W - bbox[2] + bbox[0]) / 2, 52), title, font=TITLE, fill=COLORS["text"])
subtitle = "规则路由优先：输入校验 → 翻译命令识别 → 知识库检索 → 远程大模型生成 → 历史更新与结果展示"
bbox = d.textbbox((0, 0), subtitle, font=SUBTITLE)
d.text(((W - bbox[2] + bbox[0]) / 2, 112), subtitle, font=SUBTITLE, fill=COLORS["sub"])

# Main flow nodes
pill(900, 205, 360, 78, ["开始"])
rect(900, 335, 520, 98, ["用户输入消息", "Gradio 输入框提交或发送按钮点击"])
diamond(900, 500, 390, 130, ["输入是否为空？"])
rect(420, 500, 420, 92, ["返回原历史记录", "清空输入框，不生成回复"], COLORS["result"], COLORS["gray"])
diamond(900, 690, 470, 140, ["是否为翻译命令？", "/翻译 或 /translate"])

# Translation branch
rect(420, 690, 420, 100, ["提取待翻译文本", "message.split(' ', 1)"], COLORS["process"], COLORS["blue"])
diamond(420, 850, 360, 120, ["翻译文本", "是否为空？"], COLORS["decision"], COLORS["orange"])
rect(260, 1015, 400, 100, ["返回提示信息", "请在命令后输入要翻译的文本"], COLORS["error"], COLORS["red"])
rect(600, 1015, 400, 105, ["调用翻译模块", "translator.translate(text)"], COLORS["external"], COLORS["purple"])
rect(600, 1175, 420, 105, ["自动语言检测", "中文→英文 / 英文→中文"], COLORS["external"], COLORS["purple"])
rect(600, 1335, 420, 105, ["MyMemoryTranslator", "获取双向翻译结果"], COLORS["external"], COLORS["purple"])

# Dialogue branch
rect(1300, 690, 420, 105, ["调用对话模块", "chatbot.chat(message)"], COLORS["process"], COLORS["blue"])
diamond(1300, 865, 420, 130, ["二次输入校验", "user_input.strip() 是否为空？"], COLORS["decision"], COLORS["orange"])
rect(1640, 865, 250, 94, ["返回提示", "请输入有效的消息"], COLORS["error"], COLORS["red"])
rect(1300, 1035, 420, 105, ["知识库检索", "Jieba 分词 + 关键词匹配"], COLORS["process"], COLORS["green"])
diamond(1300, 1210, 360, 130, ["知识库", "是否命中？"], COLORS["decision"], COLORS["orange"])
rect(1040, 1390, 380, 105, ["返回预设答案", "图书馆 / 食堂 / 课程等"], COLORS["process"], COLORS["green"])
rect(1500, 1390, 430, 105, ["构建系统提示词", "校园智能助手角色设定"], COLORS["process"], COLORS["blue"])
rect(1500, 1550, 430, 110, ["调用 QwenClient", "temperature=0.7, top_p=0.8"], COLORS["external"], COLORS["purple"])
rect(1500, 1715, 430, 110, ["远程 vLLM / Qwen3-14B", "HTTP POST 生成回复"], COLORS["external"], COLORS["purple"])
diamond(1500, 1885, 380, 130, ["模型调用", "是否成功？"], COLORS["decision"], COLORS["orange"])
rect(1200, 2065, 360, 105, ["异常处理", "返回友好错误信息"], COLORS["error"], COLORS["red"])
rect(1600, 2065, 360, 105, ["回复后处理", "去除 <think> 标签，空回复兜底"], COLORS["process"], COLORS["blue"])

# Merge and end
rect(900, 2200, 500, 105, ["更新对话历史", "追加 user 与 assistant 消息"], COLORS["result"], COLORS["gray"])
pill(900, 2330, 360, 78, ["返回界面展示"], COLORS["start"], COLORS["green"])

# Arrows main
arrow([(900, 244), (900, 286)], COLORS["line"])
arrow([(900, 384), (900, 435)], COLORS["line"])
arrow([(705, 500), (630, 500)], COLORS["gray"])
arrow([(900, 565), (900, 620)], COLORS["line"])
label(670, 470, "是")
label(930, 595, "否")

# Empty branch to end
arrow([(420, 546), (420, 2200), (650, 2200)], COLORS["gray"], dashed=True)

# Translation branch arrows
arrow([(665, 690), (630, 690)], COLORS["orange"])
label(710, 657, "是")
arrow([(420, 740), (420, 790)], COLORS["orange"])
arrow([(240, 850), (260, 850), (260, 965)], COLORS["red"])
label(250, 816, "是")
arrow([(420, 910), (420, 950), (600, 950), (600, 963)], COLORS["purple"])
label(500, 920, "否")
arrow([(600, 1068), (600, 1122)], COLORS["purple"])
arrow([(600, 1228), (600, 1282)], COLORS["purple"])
arrow([(600, 1388), (600, 2200), (650, 2200)], COLORS["purple"])
arrow([(260, 1065), (260, 2200), (650, 2200)], COLORS["red"], dashed=True)

# Dialogue branch arrows
arrow([(1135, 690), (1090, 690)], COLORS["blue"])
label(1085, 657, "否")
arrow([(1300, 742), (1300, 800)], COLORS["blue"])
arrow([(1510, 865), (1515, 865)], COLORS["red"])
label(1530, 830, "是")
arrow([(1300, 930), (1300, 982)], COLORS["green"])
label(1328, 950, "否")
arrow([(1300, 1088), (1300, 1145)], COLORS["green"])
arrow([(1120, 1210), (1040, 1210), (1040, 1338)], COLORS["green"])
label(1130, 1175, "是")
arrow([(1480, 1210), (1500, 1210), (1500, 1338)], COLORS["blue"])
label(1470, 1175, "否")
arrow([(1500, 1443), (1500, 1495)], COLORS["blue"])
arrow([(1500, 1605), (1500, 1660)], COLORS["purple"])
arrow([(1500, 1770), (1500, 1820)], COLORS["purple"])
arrow([(1310, 1885), (1200, 1885), (1200, 2012)], COLORS["red"])
label(1290, 1850, "否")
arrow([(1500, 1950), (1500, 1990), (1600, 1990), (1600, 2012)], COLORS["blue"])
label(1540, 1962, "是")
arrow([(1040, 1442), (1040, 2200), (650, 2200)], COLORS["green"])
arrow([(1200, 2118), (1200, 2200), (650, 2200)], COLORS["red"], dashed=True)
arrow([(1600, 2118), (1600, 2200), (1150, 2200)], COLORS["blue"])
arrow([(1640, 912), (1640, 2200), (1150, 2200)], COLORS["red"], dashed=True)

arrow([(900, 2252), (900, 2291)], COLORS["line"])

note = "注：普通对话采用“知识库优先、模型生成兜底”的混合策略；翻译命令在 app.py 中优先路由到 TranslatorModule。"
d.text((110, 2395), note, font=NOTE, fill=COLORS["sub"])

img.save("对话处理流程图.png", "PNG", optimize=True)
print("generated: 对话处理流程图.png")
