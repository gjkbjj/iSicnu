---
name: isicnu-widget
description: 为 iSicnu「个性化课表」创建、修改或检查 .iswidget 2.0 桌面小组件主题。适用于根据风格描述、参考图、用户素材或课程状态生成可导入的搭配文件。
---

# 制作 iSicnu 课表主题

用户只给仓库链接和设计描述时，直接制作可导入的 `.iswidget`。默认一个文件包含 4×2、2×2、4×4 三种独立排版，用户指定尺寸时以其要求为准。课程信息由 App 在手机上填入，无需索取账号、激活码或真实课表。

## 获取工具

安装或解压后，从含本文件的目录运行。在线阅读时可分别获取 [打包工具](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget/scripts/widget.py) 和 [格式规范](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget/references/format.md)，保留相对路径。也可以下载 [完整 Skill](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget.skill)，按 ZIP 解压后进入 isicnu-widget 目录。

## 从描述到成品

1. 提炼用户要求的风格、配色、文案和状态。用 Python 3.9+ 标准库生成起点。选择未占用的目录和输出名，输出文件放在素材目录外。

```sh
python3 scripts/widget.py init forest --name 林间 --bg '#F0F5E9' --ink '#173729' --accent '#366646'
```

2. 编辑 forest 中的 JSON 和图片。主布局为 layout.json，另有 SMALL_layout.json 和 LARGE_layout.json。详细字段、文件限制、状态优先级和图片示例见 [references/format.md](references/format.md)。若用户要求单尺寸，主布局改为目标尺寸，manifest.json 的 sizes 改为空数组，移除其余布局与未引用素材。
3. 让 NAME、TIME、ROOM、TEACHER 显示真实数据。TEXT 仅用于文案和变量。按 360×144、160×160、360×360 三种设计尺寸排版，坐标用中心点比例。maxWidth 控制文字可用宽度，长课程名会自动缩小。给长地名和系统提示留空间。底色用有符号 ARGB，如 #173729 写作 int("173729",16) - 16777216。
4. 动态主题用 states 控制图层。比如将一张有使用权的透明 PNG 保存为 img_rush.png，按规范示例加入 IMAGE 层，条件设为 ["RUSH"]。同时给原图层设置互斥条件，防止叠图。文案从示例中的 TEXT 层改起。为 FREE、DONE、FRIDAY、UNKNOWN 保留 NAME 显示无课或异常原因。静态主题移除条件和变量，合并重复层，保留一套课程字段。
5. 检查每个尺寸在不同状态下是否重叠或空白。工具默认生成配色示意图 preview.png。能渲染时用主布局的实际预览替换它，预览只用“课程名”“时间”“地点”等占位词。App 导入时会重绘。使用用户提供或有权使用的素材，独立目录中只放需要打包的文件。
6. 打包并复核最终文件。工具不会覆盖已有文件。检查失败时修复源文件再生成。

```sh
python3 scripts/widget.py build forest 林间.iswidget
python3 scripts/widget.py check 林间.iswidget
```

向用户交付可下载的 .iswidget，简述尺寸、状态和导入路径。结构检查不能代替 Android 解码、排版或真机测试。若环境不能运行脚本或发送文件，明确说明限制并提供可直接运行的完整生成脚本。无法访问仓库时请用户上传 .skill。修改现有包时先保留原文件，读取 ZIP 时只处理规范列出的根目录文件。

## 手机上使用

在支持 .iswidget 2.0 的 iSicnu 中打开「个性化课表」→「搭配」→「导入搭配」，选择文件，点「保存并使用」。在编辑器切换尺寸和「状态预览」，确认后点「设置」或「应用」。
