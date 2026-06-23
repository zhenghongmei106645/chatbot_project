$ErrorActionPreference = "Stop"

$projectDir = "C:\Users\Administrator\chatbot_project(1)"
$outputPath = Join-Path $projectDir "智能校园助手聊天系统-汇报展示PPT.pptx"

$ppLayoutBlank = 12
$msoShapeRectangle = 1
$msoShapeRoundedRectangle = 5
$msoShapeOval = 9
$msoShapeRightArrow = 33
$msoShapeDownArrow = 36
$msoShapeLine = 9
$msoTrue = -1
$msoFalse = 0

function Rgb($r, $g, $b) {
    return [int]($r + ($g * 256) + ($b * 65536))
}

$colors = @{
    Navy = Rgb 18 32 54
    Blue = Rgb 38 102 186
    Cyan = Rgb 18 166 182
    Green = Rgb 42 157 143
    Orange = Rgb 232 140 54
    Red = Rgb 213 80 74
    Purple = Rgb 113 86 190
    Ink = Rgb 38 48 64
    Muted = Rgb 101 114 130
    Light = Rgb 246 248 252
    Line = Rgb 222 228 238
    White = Rgb 255 255 255
}

function Set-Font($range, $size, $bold = $false, $color = $null) {
    $range.Font.NameFarEast = "Microsoft YaHei"
    $range.Font.Name = "Microsoft YaHei"
    $range.Font.Size = $size
    if ($bold) { $range.Font.Bold = $msoTrue } else { $range.Font.Bold = $msoFalse }
    if ($null -ne $color) { $range.Font.Color.RGB = $color }
}

function Add-Text($slide, $text, $x, $y, $w, $h, $size = 20, $bold = $false, $color = $null, $align = 1) {
    $shape = $slide.Shapes.AddTextbox(1, $x, $y, $w, $h)
    $shape.TextFrame.TextRange.Text = $text
    $shape.TextFrame.WordWrap = $msoTrue
    $shape.TextFrame.MarginLeft = 0
    $shape.TextFrame.MarginRight = 0
    $shape.TextFrame.MarginTop = 0
    $shape.TextFrame.MarginBottom = 0
    $shape.TextFrame.TextRange.ParagraphFormat.Alignment = $align
    Set-Font $shape.TextFrame.TextRange $size $bold $color
    return $shape
}

function Add-Box($slide, $text, $x, $y, $w, $h, $fill, $line, $size = 18, $bold = $false, $fontColor = $null, $radius = $true) {
    if ($radius) {
        $shape = $slide.Shapes.AddShape($msoShapeRoundedRectangle, $x, $y, $w, $h)
    } else {
        $shape = $slide.Shapes.AddShape($msoShapeRectangle, $x, $y, $w, $h)
    }
    $shape.Fill.ForeColor.RGB = $fill
    $shape.Line.ForeColor.RGB = $line
    $shape.Line.Weight = 1
    $shape.TextFrame.TextRange.Text = $text
    $shape.TextFrame.MarginLeft = 14
    $shape.TextFrame.MarginRight = 14
    $shape.TextFrame.MarginTop = 10
    $shape.TextFrame.MarginBottom = 8
    $shape.TextFrame.VerticalAnchor = 3
    $shape.TextFrame.WordWrap = $msoTrue
    Set-Font $shape.TextFrame.TextRange $size $bold $fontColor
    return $shape
}

function Add-Title($slide, $title, $subtitle = "") {
    Add-Text $slide $title 50 34 850 44 26 $true $colors.Navy | Out-Null
    if ($subtitle -ne "") {
        Add-Text $slide $subtitle 52 78 820 24 11 $false $colors.Muted | Out-Null
    }
    $line = $slide.Shapes.AddShape($msoShapeRectangle, 50, 110, 860, 2)
    $line.Fill.ForeColor.RGB = $colors.Blue
    $line.Line.Visible = $msoFalse
}

function Add-Bullets($slide, $items, $x, $y, $w, $h, $size = 17) {
    $text = ($items | ForEach-Object { "• $_" }) -join "`r"
    $shape = Add-Text $slide $text $x $y $w $h $size $false $colors.Ink
    $shape.TextFrame.TextRange.ParagraphFormat.SpaceAfter = 7
    return $shape
}

function Add-Metric($slide, $label, $value, $note, $x, $y, $w, $accent) {
    $box = Add-Box $slide "" $x $y $w 110 $colors.White $colors.Line 16 $false $colors.Ink
    $bar = $slide.Shapes.AddShape($msoShapeRectangle, $x, $y, 7, 110)
    $bar.Fill.ForeColor.RGB = $accent
    $bar.Line.Visible = $msoFalse
    Add-Text $slide $value ($x + 22) ($y + 17) ($w - 35) 34 28 $true $accent | Out-Null
    Add-Text $slide $label ($x + 22) ($y + 55) ($w - 35) 24 14 $true $colors.Navy | Out-Null
    Add-Text $slide $note ($x + 22) ($y + 80) ($w - 35) 20 10 $false $colors.Muted | Out-Null
}

function Add-Arrow($slide, $x, $y, $w, $h, $color) {
    $arrow = $slide.Shapes.AddShape($msoShapeRightArrow, $x, $y, $w, $h)
    $arrow.Fill.ForeColor.RGB = $color
    $arrow.Line.Visible = $msoFalse
    return $arrow
}

$ppt = New-Object -ComObject PowerPoint.Application
$ppt.Visible = $msoTrue
$pres = $ppt.Presentations.Add()
$pres.PageSetup.SlideSize = 13

# Slide 1
$slide = $pres.Slides.Add(1, $ppLayoutBlank)
$bg = $slide.Shapes.AddShape($msoShapeRectangle, 0, 0, 960, 540)
$bg.Fill.ForeColor.RGB = $colors.Navy
$bg.Line.Visible = $msoFalse
$accent = $slide.Shapes.AddShape($msoShapeRectangle, 0, 0, 960, 12)
$accent.Fill.ForeColor.RGB = $colors.Cyan
$accent.Line.Visible = $msoFalse
Add-Text $slide "智能校园助手聊天系统" 70 128 790 62 38 $true $colors.White | Out-Null
Add-Text $slide "基于 Qwen3-14B 与 Gradio 的校园信息问答、开放域对话和中英文翻译系统" 72 202 760 54 20 $false (Rgb 220 235 250) | Out-Null
Add-Box $slide "自然语言处理课程期末项目" 72 288 260 48 (Rgb 31 52 82) (Rgb 65 95 132) 16 $true $colors.White | Out-Null
Add-Text $slide "学生：郑红梅`r完成日期：2026年6月13日" 72 380 360 52 15 $false (Rgb 219 229 242) | Out-Null
$circle = $slide.Shapes.AddShape($msoShapeOval, 705, 96, 170, 170)
$circle.Fill.ForeColor.RGB = $colors.Cyan
$circle.Line.Visible = $msoFalse
$circle2 = $slide.Shapes.AddShape($msoShapeOval, 750, 140, 95, 95)
$circle2.Fill.ForeColor.RGB = $colors.Blue
$circle2.Line.Visible = $msoFalse
Add-Text $slide "AI`rCampus" 707 145 165 70 24 $true $colors.White 2 | Out-Null

# Slide 2
$slide = $pres.Slides.Add(2, $ppLayoutBlank)
Add-Title $slide "项目背景与建设目标" "面向校园高频信息查询场景，提升获取效率与交互体验"
Add-Box $slide "传统校园查询痛点`r`r• 信息入口分散，查找效率低`r• 服务受时间与地点限制`r• 国际化场景下存在翻译需求`r• 人工咨询难以覆盖重复问题" 58 145 380 270 $colors.White $colors.Line 16 $false $colors.Ink | Out-Null
Add-Box $slide "系统建设目标`r`r• 7×24小时自然语言问答`r• 高准确率校园知识库检索`r• 开放域问题由大模型生成回复`r• 集成中英文双向翻译`r• 普通电脑即可运行 Web 客户端" 522 145 380 270 $colors.White $colors.Line 16 $false $colors.Ink | Out-Null
Add-Arrow $slide 450 250 58 38 $colors.Cyan | Out-Null

# Slide 3
$slide = $pres.Slides.Add(3, $ppLayoutBlank)
Add-Title $slide "系统总体方案" "采用知识库检索优先 + 大模型生成兜底 + 翻译服务集成的混合式策略"
Add-Metric $slide "核心模型" "Qwen3-14B" "远程 vLLM 推理服务" 58 145 250 $colors.Blue
Add-Metric $slide "核心功能" "3 大模块" "问答、对话、翻译" 355 145 250 $colors.Green
Add-Metric $slide "运行方式" "API 调用" "客户端无需本地显存" 652 145 250 $colors.Orange
Add-Bullets $slide @(
    "特定校园问题直接命中知识库，保证答案稳定可控",
    "未命中时调用 Qwen3-14B，处理开放域和复杂表达",
    "用户可在对话内使用 /翻译，也可进入专业翻译标签页",
    "Gradio 提供多标签 Web 界面，降低演示和使用门槛"
) 88 310 790 150 17 | Out-Null

# Slide 4
$slide = $pres.Slides.Add(4, $ppLayoutBlank)
Add-Title $slide "技术栈与模块组成" "项目以 Python 为核心，围绕大语言模型应用进行模块化组织"
$techs = @(
    @("模型服务", "Qwen3-14B + vLLM`rPagedAttention / OpenAI兼容接口", $colors.Blue),
    @("Web界面", "Gradio Blocks`r聊天、翻译、系统信息多标签页", $colors.Green),
    @("业务逻辑", "ChatBotRemote + QwenClient`r健康检查、请求封装、流式输出", $colors.Orange),
    @("知识处理", "Jieba + KNOWLEDGE_BASE`r中文分词与关键词匹配", $colors.Purple),
    @("翻译能力", "deep_translator / MyMemory`r自动语言检测与中英互译", $colors.Cyan),
    @("配置测试", "config.py + test_*.py`r参数配置、连接诊断、功能验证", $colors.Red)
)
$i = 0
foreach ($t in $techs) {
    $x = 58 + (($i % 3) * 302)
    $y = 145 + ([math]::Floor($i / 3) * 150)
    Add-Box $slide "$($t[0])`r$($t[1])" $x $y 265 112 $colors.White $colors.Line 15 $false $colors.Ink | Out-Null
    $strip = $slide.Shapes.AddShape($msoShapeRectangle, $x, $y, 265, 8)
    $strip.Fill.ForeColor.RGB = $t[2]
    $strip.Line.Visible = $msoFalse
    $i++
}

# Slide 5
$slide = $pres.Slides.Add(5, $ppLayoutBlank)
Add-Title $slide "系统架构设计" "客户端-服务器分离，降低本地资源需求，便于模型集中部署和升级"
$layers = @(
    @("表示层 Presentation", "Gradio Web界面：聊天窗口、翻译页、系统信息页", $colors.Blue),
    @("应用层 Application", "对话管理、翻译服务、会话管理、路由分发", $colors.Green),
    @("业务层 Business", "意图识别、知识检索、API调用、结果处理", $colors.Orange),
    @("数据层 Data", "远程Qwen3-14B、校园知识库、翻译API", $colors.Purple)
)
$y = 135
foreach ($l in $layers) {
    Add-Box $slide "$($l[0])`r$($l[1])" 95 $y 770 72 $colors.White $colors.Line 16 $false $colors.Ink | Out-Null
    $tag = $slide.Shapes.AddShape($msoShapeRectangle, 95, $y, 12, 72)
    $tag.Fill.ForeColor.RGB = $l[2]
    $tag.Line.Visible = $msoFalse
    $y += 82
}
Add-Text $slide "关键收益：前端与模型推理解耦，多用户共享GPU资源，客户端无需加载14B模型。" 115 476 720 28 14 $true $colors.Navy | Out-Null

# Slide 6
$slide = $pres.Slides.Add(6, $ppLayoutBlank)
Add-Title $slide "对话处理流程" "输入先分流，再根据场景选择翻译、知识库或大模型生成"
$steps = @(
    @("用户输入", $colors.Navy),
    @("命令判断`r/翻译 /translate", $colors.Cyan),
    @("知识库检索`rJieba分词匹配", $colors.Green),
    @("Qwen API调用`r生成式回答", $colors.Blue),
    @("结果后处理`r清理think标签", $colors.Orange),
    @("Web输出", $colors.Purple)
)
$x = 50
for ($i = 0; $i -lt $steps.Count; $i++) {
    Add-Box $slide $steps[$i][0] $x 210 130 86 $colors.White $steps[$i][1] 14 $true $colors.Ink | Out-Null
    if ($i -lt $steps.Count - 1) {
        Add-Arrow $slide ($x + 136) 234 38 30 $colors.Line | Out-Null
    }
    $x += 152
}
Add-Bullets $slide @(
    "知识库问题平均约 0.25 秒返回，适合固定校园信息",
    "开放域问题平均约 2.4 秒，由远程 Qwen3-14B 生成",
    "翻译服务支持自动检测语言和明确方向选择两种路径"
) 92 350 760 90 17 | Out-Null

# Slide 7
$slide = $pres.Slides.Add(7, $ppLayoutBlank)
Add-Title $slide "功能展示设计" "围绕学生日常使用路径组织界面与交互"
Add-Box $slide "智能对话`r`r• 直接输入自然语言问题`r• 支持校园问答与通用交流`r• 保存聊天历史，可一键清空" 58 145 260 250 $colors.White $colors.Line 16 $false $colors.Ink | Out-Null
Add-Box $slide "知识库问答`r`r• 图书馆开放时间`r• 食堂位置与营业时间`r• 课程表查询入口`r• 考试安排与宿舍门禁" 350 145 260 250 $colors.White $colors.Line 16 $false $colors.Ink | Out-Null
Add-Box $slide "中英文翻译`r`r• 对话内快速命令 /翻译`r• 独立翻译标签页`r• 自动语言检测`r• 支持中译英、英译中" 642 145 260 250 $colors.White $colors.Line 16 $false $colors.Ink | Out-Null
Add-Text $slide "Gradio 多标签页让项目演示时能清楚分离：对话主流程、翻译能力与系统说明。" 78 438 805 34 16 $true $colors.Navy | Out-Null

# Slide 8
$slide = $pres.Slides.Add(8, $ppLayoutBlank)
Add-Title $slide "关键代码实现" "核心文件职责清晰，便于维护与替换模型"
Add-Box $slide "app.py`rWeb应用入口`r`r• 初始化 ChatBotRemote 和 TranslatorModule`r• 创建 Gradio Blocks 多标签界面`r• 绑定聊天、翻译、清空事件" 54 138 272 285 $colors.White $colors.Line 14 $false $colors.Ink | Out-Null
Add-Box $slide "chatbot_remote.py`r对话业务模块`r`r• 知识库优先检索`r• 调用远程 QwenClient`r• 支持 chat() 与 chat_stream()`r• 记录并清空历史" 344 138 272 285 $colors.White $colors.Line 14 $false $colors.Ink | Out-Null
Add-Box $slide "qwen_client.py / translator.py`r外部服务封装`r`r• /health 健康检查`r• OpenAI兼容 /v1/chat/completions`r• requests.Session 复用连接`r• 翻译模块自动检测中英文" 634 138 272 285 $colors.White $colors.Line 14 $false $colors.Ink | Out-Null
Add-Text $slide "实现重点：将复杂模型推理隐藏在 API 客户端之后，业务层只关心输入与回复。" 72 462 820 28 15 $true $colors.Blue | Out-Null

# Slide 9
$slide = $pres.Slides.Add(9, $ppLayoutBlank)
Add-Title $slide "远程模型改造亮点" "从本地加载模型改为远程 vLLM API 调用，显著降低客户端门槛"
$headers = @("对比项", "本地加载", "远程调用")
$rows = @(
    @("模型版本", "Qwen2.5-7B", "Qwen3-14B"),
    @("显存需求", "约14GB", "客户端0显存"),
    @("启动速度", "慢，需加载模型", "快，直接连接API"),
    @("推理能力", "取决于本地GPU", "vLLM优化推理"),
    @("扩展能力", "单机限制", "支持多用户并发"),
    @("输出方式", "非流式为主", "支持流式输出")
)
$table = $slide.Shapes.AddTable(7, 3, 95, 142, 770, 276).Table
for ($c = 1; $c -le 3; $c++) {
    $cell = $table.Cell(1, $c).Shape
    $cell.Fill.ForeColor.RGB = $colors.Navy
    $cell.TextFrame.TextRange.Text = $headers[$c-1]
    Set-Font $cell.TextFrame.TextRange 14 $true $colors.White
}
for ($r = 0; $r -lt $rows.Count; $r++) {
    for ($c = 1; $c -le 3; $c++) {
        $cell = $table.Cell($r + 2, $c).Shape
        if (($r % 2) -eq 0) { $cell.Fill.ForeColor.RGB = $colors.Light } else { $cell.Fill.ForeColor.RGB = $colors.White }
        $cell.TextFrame.TextRange.Text = $rows[$r][$c-1]
        Set-Font $cell.TextFrame.TextRange 13 $false $colors.Ink
    }
}
Add-Text $slide "改造后：模型集中部署，客户端只保留界面、业务分流和API封装，更适合课程演示与多人访问。" 100 450 770 40 15 $true $colors.Blue | Out-Null

# Slide 10
$slide = $pres.Slides.Add(10, $ppLayoutBlank)
Add-Title $slide "测试结果与性能评估" "功能测试覆盖知识库、开放域对话和翻译三类核心场景"
Add-Metric $slide "综合准确率" "92%" "200个样本，184个正确" 58 140 250 $colors.Blue
Add-Metric $slide "知识库问答" "98%" "100个样本，表现优秀" 355 140 250 $colors.Green
Add-Metric $slide "翻译准确率" "88%" "50组中英互译测试" 652 140 250 $colors.Orange
$chartX = 110
$chartY = 320
$barData = @(
    @("知识库检索", 0.25, $colors.Green),
    @("翻译服务", 1.3, $colors.Orange),
    @("AI对话生成", 2.4, $colors.Blue),
    @("综合平均", 1.3, $colors.Purple)
)
Add-Text $slide "平均响应时间（秒）" 110 288 260 24 15 $true $colors.Navy | Out-Null
foreach ($d in $barData) {
    Add-Text $slide $d[0] $chartX $chartY 120 20 12 $false $colors.Ink | Out-Null
    $barW = [int]($d[1] / 3.0 * 420)
    $bar = $slide.Shapes.AddShape($msoShapeRectangle, 235, $chartY + 2, $barW, 16)
    $bar.Fill.ForeColor.RGB = $d[2]
    $bar.Line.Visible = $msoFalse
    Add-Text $slide "$($d[1])s" (245 + $barW) $chartY 70 20 12 $true $colors.Ink | Out-Null
    $chartY += 38
}
Add-Text $slide "所有模块均达到课程报告设定目标：综合响应 < 3 秒，翻译准确率 > 85%，知识库问答高准确。" 110 480 740 28 14 $true $colors.Navy | Out-Null

# Slide 11
$slide = $pres.Slides.Add(11, $ppLayoutBlank)
Add-Title $slide "问题分析与优化方向" "从测试结果反推系统下一阶段可以增强的环节"
Add-Box $slide "已解决问题`r`r• 本地显存不足：改为远程 Qwen API`r• 网络连接不稳定：增加健康检查和错误提示`r• 中文检索：使用 Jieba 分词进行关键词匹配`r• 翻译入口分散：命令式与标签页两种入口并存" 58 145 390 280 $colors.White $colors.Line 15 $false $colors.Ink | Out-Null
Add-Box $slide "可优化方向`r`r• 扩充同义词和校园知识条目`r• 引入 RAG，从校园文档动态检索答案`r• 添加重试机制和常见问题缓存`r• 使用流式输出优化长回答体验`r• 接入教务、图书馆等真实数据源" 512 145 390 280 $colors.White $colors.Line 15 $false $colors.Ink | Out-Null
Add-Text $slide "核心判断：现阶段系统已经可演示、可测试；下一阶段重点是知识增强和真实系统集成。" 80 462 800 28 15 $true $colors.Blue | Out-Null

# Slide 12
$slide = $pres.Slides.Add(12, $ppLayoutBlank)
Add-Title $slide "项目总结与展望" "完成了一个完整的大模型校园助手工程实践闭环"
Add-Bullets $slide @(
    "理论层面：理解 Transformer、自注意力、大语言模型生成和机器翻译基础",
    "设计层面：完成四层架构、混合式对话策略、客户端-服务器分离方案",
    "实现层面：构建 Gradio Web 界面、远程 Qwen API 客户端、知识库检索与翻译模块",
    "验证层面：综合准确率 92%，平均响应时间 1.3 秒，达到预期目标"
) 80 145 790 140 17 | Out-Null
Add-Box $slide "未来展望`r`rRAG知识增强  |  语音交互  |  多模态问答  |  微信小程序  |  监控与缓存  |  多源校园数据融合" 90 345 780 82 (Rgb 240 247 250) (Rgb 191 219 228) 18 $true $colors.Navy | Out-Null
Add-Text $slide "谢谢观看" 0 468 960 44 28 $true $colors.Navy 2 | Out-Null

$pres.SaveAs($outputPath)
$pres.Close()
$ppt.Quit()

Write-Host "PPT已生成：$outputPath"
