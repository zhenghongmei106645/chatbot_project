from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import html


OUT = Path(r"C:\Users\Administrator\chatbot_project(1)\智能校园助手聊天系统-汇报展示PPT.pptx")

SLIDE_W = 13_333_333
SLIDE_H = 7_500_000

COLORS = {
    "navy": "122036",
    "blue": "2666BA",
    "cyan": "12A6B6",
    "green": "2A9D8F",
    "orange": "E88C36",
    "red": "D5504A",
    "purple": "7156BE",
    "ink": "263040",
    "muted": "657282",
    "light": "F6F8FC",
    "line": "DEE4EE",
    "white": "FFFFFF",
}


def emu_x(px):
    return int(px / 960 * SLIDE_W)


def emu_y(px):
    return int(px / 540 * SLIDE_H)


def esc(text):
    return html.escape(str(text), quote=False)


def tx_box(idx, text, x, y, w, h, size=18, color="ink", bold=False, align="l"):
    runs = []
    for line in str(text).split("\n"):
        runs.append(
            f'<a:r><a:rPr lang="zh-CN" sz="{int(size*100)}" b="{1 if bold else 0}">'
            f'<a:solidFill><a:srgbClr val="{COLORS[color]}"/></a:solidFill>'
            f'<a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/>'
            f'</a:rPr><a:t>{esc(line)}</a:t></a:r>'
        )
    paras = "</a:p><a:p>".join(runs)
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="Text {idx}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{emu_x(x)}" y="{emu_y(y)}"/><a:ext cx="{emu_x(w)}" cy="{emu_y(h)}"/></a:xfrm>
        <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
        <a:noFill/><a:ln><a:noFill/></a:ln>
      </p:spPr>
      <p:txBody>
        <a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0"/>
        <a:lstStyle/>
        <a:p><a:pPr algn="{align}"/>{paras}</a:p>
      </p:txBody>
    </p:sp>
    """


def shape(idx, x, y, w, h, fill="white", line="line", radius=True, text=None, size=16, color="ink", bold=False):
    geom = "roundRect" if radius else "rect"
    body = ""
    if text is not None:
        runs = []
        for line_text in str(text).split("\n"):
            runs.append(
                f'<a:r><a:rPr lang="zh-CN" sz="{int(size*100)}" b="{1 if bold else 0}">'
                f'<a:solidFill><a:srgbClr val="{COLORS[color]}"/></a:solidFill>'
                f'<a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/>'
                f'</a:rPr><a:t>{esc(line_text)}</a:t></a:r>'
            )
        paras = "</a:p><a:p>".join(runs)
        body = f"""
      <p:txBody>
        <a:bodyPr wrap="square" lIns="140000" tIns="90000" rIns="140000" bIns="80000" anchor="mid"/>
        <a:lstStyle/>
        <a:p>{paras}</a:p>
      </p:txBody>"""
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="Shape {idx}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{emu_x(x)}" y="{emu_y(y)}"/><a:ext cx="{emu_x(w)}" cy="{emu_y(h)}"/></a:xfrm>
        <a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>
        <a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill>
        <a:ln w="11000"><a:solidFill><a:srgbClr val="{COLORS[line]}"/></a:solidFill></a:ln>
      </p:spPr>{body}
    </p:sp>
    """


def arrow(idx, x, y, w, h, fill="line"):
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="Arrow {idx}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr>
        <a:xfrm><a:off x="{emu_x(x)}" y="{emu_y(y)}"/><a:ext cx="{emu_x(w)}" cy="{emu_y(h)}"/></a:xfrm>
        <a:prstGeom prst="rightArrow"><a:avLst/></a:prstGeom>
        <a:solidFill><a:srgbClr val="{COLORS[fill]}"/></a:solidFill>
        <a:ln><a:noFill/></a:ln>
      </p:spPr>
    </p:sp>
    """


def title(shapes, title_text, subtitle=""):
    shapes.append(tx_box(len(shapes)+2, title_text, 50, 34, 850, 44, 26, "navy", True))
    if subtitle:
        shapes.append(tx_box(len(shapes)+2, subtitle, 52, 78, 820, 24, 11, "muted"))
    shapes.append(shape(len(shapes)+2, 50, 110, 860, 2, "blue", "blue", False))


def bullets(items):
    return "\n".join(f"• {item}" for item in items)


def metric(shapes, label, value, note, x, y, w, accent):
    shapes.append(shape(len(shapes)+2, x, y, w, 110, "white", "line", True))
    shapes.append(shape(len(shapes)+2, x, y, 7, 110, accent, accent, False))
    shapes.append(tx_box(len(shapes)+2, value, x+22, y+15, w-35, 36, 28, accent, True))
    shapes.append(tx_box(len(shapes)+2, label, x+22, y+55, w-35, 24, 14, "navy", True))
    shapes.append(tx_box(len(shapes)+2, note, x+22, y+80, w-35, 20, 10, "muted"))


def slide_xml(shapes):
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree>
    <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
    <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    {''.join(shapes)}
  </p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def build_slides():
    slides = []

    s = []
    s.append(shape(2, 0, 0, 960, 540, "navy", "navy", False))
    s.append(shape(3, 0, 0, 960, 12, "cyan", "cyan", False))
    s.append(tx_box(4, "智能校园助手聊天系统", 70, 128, 790, 62, 38, "white", True))
    s.append(tx_box(5, "基于 Qwen3-14B 与 Gradio 的校园信息问答、开放域对话和中英文翻译系统", 72, 202, 760, 54, 20, "light"))
    s.append(shape(6, 72, 288, 260, 48, "blue", "cyan", True, "自然语言处理课程期末项目", 16, "white", True))
    s.append(tx_box(7, "学生：郑红梅\n完成日期：2026年6月13日", 72, 380, 360, 52, 15, "light"))
    s.append(shape(8, 705, 96, 170, 170, "cyan", "cyan", True))
    s.append(shape(9, 750, 140, 95, 95, "blue", "blue", True))
    s.append(tx_box(10, "AI\nCampus", 707, 145, 165, 70, 24, "white", True, "ctr"))
    slides.append(s)

    s = []
    title(s, "项目背景与建设目标", "面向校园高频信息查询场景，提升获取效率与交互体验")
    s.append(shape(5, 58, 145, 380, 270, "white", "line", True, "传统校园查询痛点\n\n• 信息入口分散，查找效率低\n• 服务受时间与地点限制\n• 国际化场景下存在翻译需求\n• 人工咨询难以覆盖重复问题", 16))
    s.append(shape(6, 522, 145, 380, 270, "white", "line", True, "系统建设目标\n\n• 7×24小时自然语言问答\n• 高准确率校园知识库检索\n• 开放域问题由大模型生成回复\n• 集成中英文双向翻译\n• 普通电脑即可运行 Web 客户端", 16))
    s.append(arrow(7, 450, 250, 58, 38, "cyan"))
    slides.append(s)

    s = []
    title(s, "系统总体方案", "采用知识库检索优先 + 大模型生成兜底 + 翻译服务集成的混合式策略")
    metric(s, "核心模型", "Qwen3-14B", "远程 vLLM 推理服务", 58, 145, 250, "blue")
    metric(s, "核心功能", "3 大模块", "问答、对话、翻译", 355, 145, 250, "green")
    metric(s, "运行方式", "API 调用", "客户端无需本地显存", 652, 145, 250, "orange")
    s.append(tx_box(14, bullets([
        "特定校园问题直接命中知识库，保证答案稳定可控",
        "未命中时调用 Qwen3-14B，处理开放域和复杂表达",
        "用户可在对话内使用 /翻译，也可进入专业翻译标签页",
        "Gradio 提供多标签 Web 界面，降低演示和使用门槛",
    ]), 88, 310, 790, 150, 17))
    slides.append(s)

    s = []
    title(s, "技术栈与模块组成", "项目以 Python 为核心，围绕大语言模型应用进行模块化组织")
    techs = [
        ("模型服务", "Qwen3-14B + vLLM\nPagedAttention / OpenAI兼容接口", "blue"),
        ("Web界面", "Gradio Blocks\n聊天、翻译、系统信息多标签页", "green"),
        ("业务逻辑", "ChatBotRemote + QwenClient\n健康检查、请求封装、流式输出", "orange"),
        ("知识处理", "Jieba + KNOWLEDGE_BASE\n中文分词与关键词匹配", "purple"),
        ("翻译能力", "deep_translator / MyMemory\n自动语言检测与中英互译", "cyan"),
        ("配置测试", "config.py + test_*.py\n参数配置、连接诊断、功能验证", "red"),
    ]
    for i, (head, body, c) in enumerate(techs):
        x = 58 + (i % 3) * 302
        y = 145 + (i // 3) * 150
        s.append(shape(5+i*2, x, y, 265, 112, "white", "line", True, f"{head}\n{body}", 15))
        s.append(shape(6+i*2, x, y, 265, 8, c, c, False))
    slides.append(s)

    s = []
    title(s, "系统架构设计", "客户端-服务器分离，降低本地资源需求，便于模型集中部署和升级")
    layers = [
        ("表示层 Presentation", "Gradio Web界面：聊天窗口、翻译页、系统信息页", "blue"),
        ("应用层 Application", "对话管理、翻译服务、会话管理、路由分发", "green"),
        ("业务层 Business", "意图识别、知识检索、API调用、结果处理", "orange"),
        ("数据层 Data", "远程Qwen3-14B、校园知识库、翻译API", "purple"),
    ]
    y = 135
    for i, (head, body, c) in enumerate(layers):
        s.append(shape(5+i*2, 95, y, 770, 72, "white", "line", True, f"{head}\n{body}", 16))
        s.append(shape(6+i*2, 95, y, 12, 72, c, c, False))
        y += 82
    s.append(tx_box(14, "关键收益：前端与模型推理解耦，多用户共享GPU资源，客户端无需加载14B模型。", 115, 476, 720, 28, 14, "navy", True))
    slides.append(s)

    s = []
    title(s, "对话处理流程", "输入先分流，再根据场景选择翻译、知识库或大模型生成")
    steps = [
        ("用户输入", "navy"),
        ("命令判断\n/翻译 /translate", "cyan"),
        ("知识库检索\nJieba分词匹配", "green"),
        ("Qwen API调用\n生成式回答", "blue"),
        ("结果后处理\n清理think标签", "orange"),
        ("Web输出", "purple"),
    ]
    x = 50
    for i, (txt, c) in enumerate(steps):
        s.append(shape(5+i*2, x, 210, 130, 86, "white", c, True, txt, 14, "ink", True))
        if i < len(steps) - 1:
            s.append(arrow(6+i*2, x+136, 234, 38, 30, "line"))
        x += 152
    s.append(tx_box(20, bullets([
        "知识库问题平均约 0.25 秒返回，适合固定校园信息",
        "开放域问题平均约 2.4 秒，由远程 Qwen3-14B 生成",
        "翻译服务支持自动检测语言和明确方向选择两种路径",
    ]), 92, 350, 760, 90, 17))
    slides.append(s)

    s = []
    title(s, "功能展示设计", "围绕学生日常使用路径组织界面与交互")
    s.append(shape(5, 58, 145, 260, 250, "white", "line", True, "智能对话\n\n• 直接输入自然语言问题\n• 支持校园问答与通用交流\n• 保存聊天历史，可一键清空", 16))
    s.append(shape(6, 350, 145, 260, 250, "white", "line", True, "知识库问答\n\n• 图书馆开放时间\n• 食堂位置与营业时间\n• 课程表查询入口\n• 考试安排与宿舍门禁", 16))
    s.append(shape(7, 642, 145, 260, 250, "white", "line", True, "中英文翻译\n\n• 对话内快速命令 /翻译\n• 独立翻译标签页\n• 自动语言检测\n• 支持中译英、英译中", 16))
    s.append(tx_box(8, "Gradio 多标签页让项目演示时能清楚分离：对话主流程、翻译能力与系统说明。", 78, 438, 805, 34, 16, "navy", True))
    slides.append(s)

    s = []
    title(s, "关键代码实现", "核心文件职责清晰，便于维护与替换模型")
    s.append(shape(5, 54, 138, 272, 285, "white", "line", True, "app.py\nWeb应用入口\n\n• 初始化 ChatBotRemote 和 TranslatorModule\n• 创建 Gradio Blocks 多标签界面\n• 绑定聊天、翻译、清空事件", 14))
    s.append(shape(6, 344, 138, 272, 285, "white", "line", True, "chatbot_remote.py\n对话业务模块\n\n• 知识库优先检索\n• 调用远程 QwenClient\n• 支持 chat() 与 chat_stream()\n• 记录并清空历史", 14))
    s.append(shape(7, 634, 138, 272, 285, "white", "line", True, "qwen_client.py / translator.py\n外部服务封装\n\n• /health 健康检查\n• OpenAI兼容 /v1/chat/completions\n• requests.Session 复用连接\n• 翻译模块自动检测中英文", 14))
    s.append(tx_box(8, "实现重点：将复杂模型推理隐藏在 API 客户端之后，业务层只关心输入与回复。", 72, 462, 820, 28, 15, "blue", True))
    slides.append(s)

    s = []
    title(s, "远程模型改造亮点", "从本地加载模型改为远程 vLLM API 调用，显著降低客户端门槛")
    table_text = (
        "对比项          本地加载                 远程调用\n"
        "模型版本        Qwen2.5-7B              Qwen3-14B\n"
        "显存需求        约14GB                  客户端0显存\n"
        "启动速度        慢，需加载模型           快，直接连接API\n"
        "推理能力        取决于本地GPU            vLLM优化推理\n"
        "扩展能力        单机限制                 支持多用户并发\n"
        "输出方式        非流式为主               支持流式输出"
    )
    s.append(shape(5, 95, 142, 770, 276, "white", "line", True, table_text, 15))
    s.append(shape(6, 95, 142, 770, 38, "navy", "navy", False))
    s.append(tx_box(7, "对比项          本地加载                 远程调用", 112, 151, 720, 22, 15, "white", True))
    s.append(tx_box(8, "改造后：模型集中部署，客户端只保留界面、业务分流和API封装，更适合课程演示与多人访问。", 100, 450, 770, 40, 15, "blue", True))
    slides.append(s)

    s = []
    title(s, "测试结果与性能评估", "功能测试覆盖知识库、开放域对话和翻译三类核心场景")
    metric(s, "综合准确率", "92%", "200个样本，184个正确", 58, 140, 250, "blue")
    metric(s, "知识库问答", "98%", "100个样本，表现优秀", 355, 140, 250, "green")
    metric(s, "翻译准确率", "88%", "50组中英互译测试", 652, 140, 250, "orange")
    s.append(tx_box(14, "平均响应时间（秒）", 110, 288, 260, 24, 15, "navy", True))
    bars = [("知识库检索", 0.25, "green"), ("翻译服务", 1.3, "orange"), ("AI对话生成", 2.4, "blue"), ("综合平均", 1.3, "purple")]
    y = 320
    for i, (lab, val, c) in enumerate(bars):
        s.append(tx_box(15+i*3, lab, 110, y, 120, 20, 12))
        s.append(shape(16+i*3, 235, y+2, int(val/3*420), 16, c, c, False))
        s.append(tx_box(17+i*3, f"{val}s", 245+int(val/3*420), y, 70, 20, 12, "ink", True))
        y += 38
    s.append(tx_box(28, "所有模块均达到课程报告设定目标：综合响应 < 3 秒，翻译准确率 > 85%，知识库问答高准确。", 110, 480, 740, 28, 14, "navy", True))
    slides.append(s)

    s = []
    title(s, "问题分析与优化方向", "从测试结果反推系统下一阶段可以增强的环节")
    s.append(shape(5, 58, 145, 390, 280, "white", "line", True, "已解决问题\n\n• 本地显存不足：改为远程 Qwen API\n• 网络连接不稳定：增加健康检查和错误提示\n• 中文检索：使用 Jieba 分词进行关键词匹配\n• 翻译入口分散：命令式与标签页两种入口并存", 15))
    s.append(shape(6, 512, 145, 390, 280, "white", "line", True, "可优化方向\n\n• 扩充同义词和校园知识条目\n• 引入 RAG，从校园文档动态检索答案\n• 添加重试机制和常见问题缓存\n• 使用流式输出优化长回答体验\n• 接入教务、图书馆等真实数据源", 15))
    s.append(tx_box(7, "核心判断：现阶段系统已经可演示、可测试；下一阶段重点是知识增强和真实系统集成。", 80, 462, 800, 28, 15, "blue", True))
    slides.append(s)

    s = []
    title(s, "项目总结与展望", "完成了一个完整的大模型校园助手工程实践闭环")
    s.append(tx_box(5, bullets([
        "理论层面：理解 Transformer、自注意力、大语言模型生成和机器翻译基础",
        "设计层面：完成四层架构、混合式对话策略、客户端-服务器分离方案",
        "实现层面：构建 Gradio Web 界面、远程 Qwen API 客户端、知识库检索与翻译模块",
        "验证层面：综合准确率 92%，平均响应时间 1.3 秒，达到预期目标",
    ]), 80, 145, 790, 140, 17))
    s.append(shape(6, 90, 345, 780, 82, "light", "cyan", True, "未来展望\n\nRAG知识增强  |  语音交互  |  多模态问答  |  微信小程序  |  监控与缓存  |  多源校园数据融合", 18, "navy", True))
    s.append(tx_box(7, "谢谢观看", 0, 468, 960, 44, 28, "navy", True, "ctr"))
    slides.append(s)

    return slides


def write_pptx(slides):
    slide_count = len(slides)
    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
    ]
    for i in range(1, slide_count + 1):
        content_types.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
    content_types.append('</Types>')

    pres_slds = "\n".join(
        f'<p:sldId id="{255+i}" r:id="rId{i}"/>' for i in range(1, slide_count + 1)
    )
    presentation = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId{slide_count+1}"/></p:sldMasterIdLst>
  <p:sldIdLst>{pres_slds}</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="wide"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>"""

    pres_rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
                 '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
    for i in range(1, slide_count + 1):
        pres_rels.append(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
    pres_rels.append(f'<Relationship Id="rId{slide_count+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>')
    pres_rels.append(f'<Relationship Id="rId{slide_count+2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>')
    pres_rels.append('</Relationships>')

    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""

    app = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
 xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Codex</Application><PresentationFormat>宽屏</PresentationFormat><Slides>{slide_count}</Slides>
</Properties>"""
    core = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:dcterms="http://purl.org/dc/terms/"
 xmlns:dcmitype="http://purl.org/dc/dcmitype/"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>智能校园助手聊天系统-汇报展示PPT</dc:title>
  <dc:creator>Codex</dc:creator>
  <cp:lastModifiedBy>Codex</cp:lastModifiedBy>
</cp:coreProperties>"""

    theme = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Office Theme">
  <a:themeElements><a:clrScheme name="Office"><a:dk1><a:srgbClr val="000000"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="1F497D"/></a:dk2><a:lt2><a:srgbClr val="EEECE1"/></a:lt2><a:accent1><a:srgbClr val="2666BA"/></a:accent1><a:accent2><a:srgbClr val="2A9D8F"/></a:accent2><a:accent3><a:srgbClr val="E88C36"/></a:accent3><a:accent4><a:srgbClr val="7156BE"/></a:accent4><a:accent5><a:srgbClr val="12A6B6"/></a:accent5><a:accent6><a:srgbClr val="D5504A"/></a:accent6><a:hlink><a:srgbClr val="0000FF"/></a:hlink><a:folHlink><a:srgbClr val="800080"/></a:folHlink></a:clrScheme><a:fontScheme name="Office"><a:majorFont><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:majorFont><a:minorFont><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:minorFont></a:fontScheme><a:fmtScheme name="Office"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme></a:themeElements>
</a:theme>"""

    slide_layout = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
 <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>"""
    slide_master = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
 <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
 <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
 <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
 <p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles>
</p:sldMaster>"""
    master_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
 <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>"""

    with ZipFile(OUT, "w", ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", "\n".join(content_types))
        z.writestr("_rels/.rels", root_rels)
        z.writestr("docProps/app.xml", app)
        z.writestr("docProps/core.xml", core)
        z.writestr("ppt/presentation.xml", presentation)
        z.writestr("ppt/_rels/presentation.xml.rels", "\n".join(pres_rels))
        z.writestr("ppt/theme/theme1.xml", theme)
        z.writestr("ppt/slideMasters/slideMaster1.xml", slide_master)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", master_rels)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", slide_layout)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>""")
        for i, shapes in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{i}.xml", slide_xml(shapes))
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"/>""")


if __name__ == "__main__":
    write_pptx(build_slides())
    print(f"PPT已生成：{OUT}")
