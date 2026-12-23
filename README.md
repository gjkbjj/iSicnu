# iSicnu

一站式四川师范大学服务平台，包名 `com.gakiji.isicnu`，支持 Android 12 及以上系统。

## 用 AI 做专属课表小组件

把本仓库链接和想要的风格发给能联网、运行 Python 并生成文件的 AI。可以直接复制这句话，换掉里面的设计要求。

> 请打开 https://github.com/gjkbjj/iSicnu ，按 README 里的小组件开发 Skill 做一套薄荷绿手绘风课表。上课前 5 分钟提醒我出门，没课时显示“今天归我”。把 2×2、4×2、4×4 打包在一起，检查后直接给我可导入的 .iswidget 文件。

**给 AI 的入口**　请读取 [SKILL.md](https://github.com/gjkbjj/iSicnu/blob/v2/skills/isicnu-widget/SKILL.md)（[纯文本](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget/SKILL.md)），按[格式规范](https://github.com/gjkbjj/iSicnu/blob/v2/skills/isicnu-widget/references/format.md)和[打包工具](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget/scripts/widget.py)生成主题。工具只需 Python 3.9 及以上版本。

- **AI 无法打开链接时**，可[下载完整开发规范 .skill](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget.skill) 发给它。若不支持该后缀，改为 `.zip` 解压后上传其中的文件。
- **手机导入**　使用支持 `.iswidget 2.0` 的新版 iSicnu，在「个性化课表 → 搭配 → 导入搭配」选择 AI 生成的 `.iswidget`，点「保存并使用」，预览后点「设置」或「应用」。旧版 1.6.0 不支持。
- **保护隐私**　AI 只需要设计要求和你想使用的素材。课程、时间和地点由手机自动填入，无需上传课表、账号或设备码。

## 下载与更新

从 [Releases](https://github.com/gjkbjj/iSicnu/releases/latest) 下载最新的 `iSicnu-版本号.apk`。

查看 [1.6 更新说明](docs/releases/v1.6.0.md)。

App 支持自动检测更新，也可以在个人中心点击“检查更新”。从 0.24.0 起，检测到有效正式更新后必须更新，不提供关闭或跳过。同签名版本可覆盖安装并保留本机账号和缓存。

## 开源来源与许可

- **趣智校园**的设备控制和使用码规则参考并改编自 [LinYu](https://github.com/yehu-imei/linyu)（LinYu Contributors，MIT）。
- **U净洗衣**的登录、订单查询、下单和支付功能改编自 [SchedR](https://github.com/Alansmaolt/SchedR)（Youwu contributors、RachelDing contributors，MIT）。

[查看上游版本、具体文件、改编范围和完整许可](docs/service-credits.md)。

## 教务密码与课表安全

- **密码的去向**：教务密码只通过学校的 HTTPS 统一认证服务用于登录。iSicnu 不把教务密码发给项目服务器或 GitHub。
- **密码的保存**：只有你主动开启「快速登录 · Beta」，才会在本机保存教务密码。密码用 Android Keystore 管理的 AES-256 密钥加密，写入 App 私有目录。关闭快速登录或退出账号可以删除保存的密码。
- **课表的来源**：App 使用校方登录会话直接读取本科或研究生课表，本机缓存按账号隔离并加密。

[查看登录、密码存储与课表读取源码节选](docs/source-review.md)。

## iSicnu 1.0 公测

欢迎使用 iSicnu，

这是 iSicnu 的首个公测版。登录川师账号，就能在手机上查看课表、找空教室，处理常用校园事务。

- **课表与学业**：查看上课时间、教室、成绩和考试安排。
- **空闲教室**：按校区、日期和时段找自习教室。
- **图书馆**：查看座位预约和借阅信息。
- **校园一卡通**：查看余额和消费记录，打开校园付款码。
- **校园通知**：查看学校公告和狮谷热榜。
- **AI 助手**：配置 DeepSeek API Key 后，可用自然语言查课表、找空教室和整理日程。

[版本说明](docs/releases/v1.0.3.md)

## 更新日志

每个 Release 都包含本次更新说明、安装包和 SHA-256 校验值。

项目持续开发中，校园服务可用性取决于学校账号权限和网络环境。所有功能使用真实数据；校园会话及缓存按账号在设备本地加密保存。
