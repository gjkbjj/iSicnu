# 趣智校园与 U净洗衣的开源来源

## 趣智校园 · LinYu

iSicnu 自 0.24.0 起提供趣智校园服务。账号登录、云端设备控制和使用码界面参考了 [yehu-imei/LinYu](https://github.com/yehu-imei/linyu)，使用码额度与日期判断改编自该项目。iSicnu 按校园账号隔离会话，并在控制设备前核对订单归属。

Copyright (c) 2026 LinYu Contributors · [MIT 许可全文](licenses/LinYu-MIT.txt)

以下链接以 [LinYu v3.1.1](https://github.com/yehu-imei/linyu/tree/202e9519fba17a5e84c46806ba0c150977741980) 为核对版本。最初接入时未记录完整提交号。

[API-qzxy.md](https://github.com/yehu-imei/linyu/blob/202e9519fba17a5e84c46806ba0c150977741980/API-qzxy.md)、[QzxyService.kt](https://github.com/yehu-imei/linyu/blob/202e9519fba17a5e84c46806ba0c150977741980/app/src/main/java/com/hualala/linyu/api/QzxyService.kt)、[ShowerController.kt](https://github.com/yehu-imei/linyu/blob/202e9519fba17a5e84c46806ba0c150977741980/app/src/main/java/com/hualala/linyu/data/ShowerController.kt)、[UseCodePolicy.kt](https://github.com/yehu-imei/linyu/blob/202e9519fba17a5e84c46806ba0c150977741980/app/src/main/java/com/hualala/linyu/data/UseCodePolicy.kt)、[UseCodeSection.kt](https://github.com/yehu-imei/linyu/blob/202e9519fba17a5e84c46806ba0c150977741980/app/src/main/java/com/hualala/linyu/ui/UseCodeSection.kt)

## U净洗衣 · SchedR

iSicnu 自 1.5.0 起提供 U净洗衣服务。短信登录、洗衣订单查询与状态展示改编自 [Alansmaolt/SchedR](https://github.com/Alansmaolt/SchedR)。后续版本的扫码下单和支付宝支付也改编自该项目。iSicnu 仅接入洗衣业务，支付方式限支付宝。

Copyright (c) 2026 Youwu contributors

Copyright (c) 2026 RachelDing contributors · [MIT 许可全文](licenses/SchedR-MIT.txt)

最初接入时记录的上游提交为 `6f2cf6c91568479b545ec4ff2a208642ad18ce00`，目前无法从上游公开仓库获取。下单与支付功能采用 [SchedR v2.1.94](https://github.com/Alansmaolt/SchedR/tree/29f799e8d3bca4028b6d0a492a065d23a4894751)。以下文件链接均指向该版本。

[UJingApi.kt](https://github.com/Alansmaolt/SchedR/blob/29f799e8d3bca4028b6d0a492a065d23a4894751/app/src/main/java/com/schedule/rachelding/data/ujing/UJingApi.kt)、[UJingViewModel.kt](https://github.com/Alansmaolt/SchedR/blob/29f799e8d3bca4028b6d0a492a065d23a4894751/app/src/main/java/com/schedule/rachelding/ui/ujing/UJingViewModel.kt)、[UJingWasherOrderScreen.kt](https://github.com/Alansmaolt/SchedR/blob/29f799e8d3bca4028b6d0a492a065d23a4894751/app/src/main/java/com/schedule/rachelding/ui/ujing/UJingWasherOrderScreen.kt)

## 许可范围

上述版权声明与 MIT 许可适用于相应上游作品。包含这些功能的 iSicnu 安装包在 `assets/licenses/` 下随附相应的许可全文。上述许可不涵盖 iSicnu 的其他代码，也不代表服务提供方对 iSicnu 的官方授权。
