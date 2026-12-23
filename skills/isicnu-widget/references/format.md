# iSicnu 课表搭配文件 2.0

新版可导入 1.0 和 2.0，导出统一使用 2.0。旧搭配继续展示最近一门课，包括后续日期的预告。只有使用了显示条件或动态变量的尺寸才按今天的课表切换。

扩展名为 `.iswidget`，MIME 类型为 `application/vnd.isicnu.widget`。文件是 ZIP，根目录中的条目名唯一，不包含路径。JSON 使用 UTF-8。

| 条目 | 内容 | 解压上限 |
| --- | --- | --- |
| manifest.json | 格式标识、版本、搭配名称和可选背景文件名 | 4 KiB |
| layout.json | 画布尺寸、可选底色和有序元素数组 | 256 KiB |
| preview.png | 仅供展示的预览，导入时用本机课表重新绘制 | 3 MiB |
| background.png 或 background.jpg | 可选的用户背景图片，不能与底色同时指定 | 6 MiB |
| SMALL_layout.json 等 | 其他尺寸的布局，使用尺寸名加下划线作前缀 | 每个 256 KiB |
| SMALL_background.png 等 | 其他尺寸的可选背景，同样支持 JPG | 每张 6 MiB |
| img_标识.png | 各尺寸共用的 PNG 图片图层，最多 32 张 | 每张 1 MiB |

导入限制为 10 MiB，导出时解压总量最多 9 MiB。图片图层长宽各不超过 480 像素，背景与预览长宽各不超过 1600 像素。只接受已引用的条目，不写出 ZIP 中的路径。

## manifest.json

```json
{"format":"iswidget","version":"2.0","name":"三尺寸课表","sizes":["SMALL","LARGE"],"background":"background.png","SMALL_background":"SMALL_background.png"}
```

2.0 必须提供 sizes，只列出主布局以外的尺寸，单尺寸填空数组。上例中主布局为 WIDE，另需 SMALL_layout.json 和 LARGE_layout.json。两份背景分别属于 WIDE 和 SMALL。1.0 使用单一布局，无需 sizes。

名称为 1 到 32 个字符，不能含控制字符。没有背景图片时省略 background。同名导入自动添加编号。

## layout.json

```json
{"size":"WIDE","elements":[{"field":"NAME","x":0.5,"y":0.35,"size":26,"color":-14606820,"font":"BRUSH","bold":false,"vertical":false,"angle":0}]}
```

- size 可选 SMALL、WIDE、LARGE，分别对应 2×2、4×2、4×4。可选 background 是有符号 ARGB 整数，0 表示透明。stretch 为 true 时将装饰底图拉伸至整个画布，默认按比例居中裁剪。
- elements 含 1 至 64 项，按绘制顺序排列。field 支持 NAME、TIME、ROOM、TEACHER、TEXT 和 IMAGE。只有 TEXT 读取自定义 text，最多 60 个字符。
- x 和 y 为中心点在画布中的相对位置，范围 0 到 1。字号 size 为 8 到 80，angle 为 -180 到 180 度。maxWidth 为相对于安全宽度的比例，取 0.05 到 1，默认 1。
- font 为 SYSTEM、SANS、SERIF、MONO、BRUSH 或 FILE。本地字体只传 fontName 和内容摘要 fontId，缺少对应字体时使用系统默认。字体文件不随包分发。
- instruction 为可选 AI 描述，最多 300 个字符。分享和接收双方分别确认，导入不自动调用 AI。文件不携带课程绑定数据、AI 改写结果、账号或密钥。自定义文字及图片由分享者自行确认。

手动裁剪的位置和缩放保存在本机搭配中。导出时仅写入裁剪框内的背景图，接收方可以在该范围内继续裁剪。

## 图片与状态

下例为只在上课前 5 分钟出现的两个图层。图片标识允许 1 至 40 个英文字母、数字、下划线或短横线。IMAGE 的 size 表示相对于画布宽度的百分比，仍限制在 8 到 80 之间。cover 为 true 时居中裁剪铺满，放在最底层即可作为状态背景。

```json
[
  {"field":"IMAGE","image":"img_rush.png","states":["RUSH"],"x":0.8,"y":0.5,"size":32,"font":"SYSTEM","color":-1},
  {"field":"TEXT","text":"还有{距上课}","states":["RUSH"],"x":0.3,"y":0.5,"size":18,"font":"SYSTEM","color":-16777216}
]
```

states 为空或缺省时始终显示，否则匹配列表中的任意状态即可。每天只取尚未结束的第一门课，按开始时间排序。下表中先匹配的状态优先。

| 状态 | 触发条件 |
| --- | --- |
| UNKNOWN | 登录、同步、认证、学期或课程时间等信息不可用，NAME 显示具体原因 |
| FREE | 今天没有安排课程 |
| FRIDAY、DONE | 今天有课且已全部结束，周五使用 FRIDAY |
| ENDING、CLASS | 正在上课，最后 5 分钟使用 ENDING |
| RUSH、SOON | 距上课不超过 5 分钟或 30 分钟 |
| BREAK | 今天已有课结束，稍后还有课 |
| EARLY | 首课开始时间早于 09:00 |
| BUSY | 当天至少 4 条课程安排 |
| NEXT | 其余待上课时间 |

TEXT 支持 `{星期}`、`{状态}`、`{剩余课程}`（含当前课）、`{距上课}`、`{距下课}`。倒计时向上取整到分钟，含“分钟”单位，不适用时显示“—”。旧版同名占位文字按原文保留。2.0 手工编写带变量的图层时显式提供 states 数组或 literal=false。

桌面按状态边界和午夜安排刷新，仅显示倒计时时额外安排分钟刷新。系统省电限制和精确闹钟权限可能影响实际刷新时间。编辑器的状态模拟只影响预览。
