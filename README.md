# iSicnu

一站式四川师范大学服务平台，包名 `com.gakiji.isicnu`，支持 Android 12 及以上系统。

## 用 AI 做专属课表小组件

把本仓库链接和想要的风格发给能联网、运行 Python 并生成文件的 AI。可以直接复制这句话，换掉里面的设计要求。

> 请打开 https://github.com/gjkbjj/iSicnu ，按 README 里的小组件开发 Skill 做一套薄荷绿手绘风课表。上课前 5 分钟提醒我出门，没课时显示“今天归我”。把 2×2、4×2、4×4 打包在一起，检查后直接给我可导入的 .iswidget 文件。

**给 AI 的入口**　请读取 [SKILL.md](https://github.com/gjkbjj/iSicnu/blob/v2/skills/isicnu-widget/SKILL.md)（[纯文本](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget/SKILL.md)），按[格式规范](https://github.com/gjkbjj/iSicnu/blob/v2/skills/isicnu-widget/references/format.md)和[打包工具](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget/scripts/widget.py)生成主题。工具只需 Python 3.9 及以上版本。

- **AI 无法打开链接时**，可[下载完整开发规范 .skill](https://raw.githubusercontent.com/gjkbjj/iSicnu/v2/skills/isicnu-widget.skill) 发给它。若不支持该后缀，改为 `.zip` 解压后上传其中的文件。
- **手机导入**　使用支持 `.iswidget 2.0` 的新版 iSicnu，在「个性化课表 → 搭配 → 导入搭配」选择 AI 生成的 `.iswidget`，点「保存并使用」，预览后点「设置」或「应用」。旧版 1.6.0 不支持。
- **保护隐私**　AI 只需要设计要求和你想使用的素材。课程、时间和地点由手机自动填入，无需上传课表、账号或设备码。

## 新版与旧版

这里是 iSicnu 的 [v2 更新分支](https://github.com/gjkbjj/iSicnu/tree/v2)。新版尚未正式发布。后续下载链接和更新说明在本页公布。

[旧版 1.6.0](https://github.com/gjkbjj/iSicnu/releases/tag/v1.6.0) 停止维护，原有激活名额保留。新旧签名不同，无法直接覆盖安装。卸载会清除本地账号、设置和缓存，请先保存需要的数据。旧版不会收到新版的强制更新。

## 设备激活

1. 首次使用新版时，将应用显示的完整 `SG2-` 设备码发送到 iSicnu QQ 群（1130221607），收到回复后点击「刷新状态」。
2. 同一 QQ 账号可分别绑定一台旧版设备和一台新版设备。同一设备码只能由一个 QQ 账号绑定。
3. 同一手机、系统用户和签名下重装新版，联网后会自动恢复授权。更换手机、切换系统用户、恢复出厂设置或更换签名后，设备码可能变化。用原 QQ 账号在群内发送 `/换绑新设备 新设备码`，替换之前的新版绑定。
4. 退群后两套授权都会撤销。已安装的应用在联网复核时生效。

新版在本机根据 Android 提供的应用范围标识生成设备码。原始标识不会上传。机器人保存 QQ 与设备码的绑定，公开名单仅包含新版授权摘要。

## 开源来源与许可

- **趣智校园**的设备控制和使用码规则参考并改编自 [LinYu](https://github.com/yehu-imei/linyu)（LinYu Contributors，MIT）。
- **U净洗衣**的登录、订单查询、下单和支付功能改编自 [SchedR](https://github.com/Alansmaolt/SchedR)（Youwu contributors、RachelDing contributors，MIT）。

[查看上游版本、具体文件、改编范围和完整许可](docs/service-credits.md)。

## 教务密码与课表安全

- **密码的去向**：教务密码只通过学校的 HTTPS 统一认证服务用于登录。iSicnu 不把教务密码发给项目服务器或 GitHub。
- **密码的保存**：只有你主动开启「快速登录 · Beta」，才会在本机保存教务密码。密码用 Android Keystore 管理的 AES-256 密钥加密，写入 App 私有目录。关闭快速登录或退出账号可以删除保存的密码。
- **课表的来源**：App 使用校方登录会话直接读取本科或研究生课表，本机缓存按账号隔离并加密。

[查看登录、密码存储与课表读取源码节选](docs/source-review.md)。
