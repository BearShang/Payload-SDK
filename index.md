# Payload-SDK

**当前采用 DJI-PSDK_v1.0（`aac4c4a`），待上板。** 此版已更新 PCB 和 PWR、MCU 两页原理图。设计文件见[板卡入口](hardware/DJI-PSDK_v1.0/index.md)，板框、网表和线宽规则见[布局前记录](hardware/DJI-PSDK_v1.0/PCB-baseline.md)。

**停点**　12 月 9 日的[整图审查结论](https://github.com/BearShang/DJI-PSDK-Board/blob/7bfd37e8c93c3f79283d36d50760710bef8f85fc/review.md#整图审查结论)对应 `7bfd37e`。接手时先对照[两版设计差异](https://github.com/BearShang/DJI-PSDK-Board/compare/7bfd37e8c93c3f79283d36d50760710bef8f85fc...aac4c4aea55f1e9a1635c21aa0478dcded849fe7)，再复核[样板待核对项](https://github.com/BearShang/DJI-PSDK-Board/blob/7bfd37e8c93c3f79283d36d50760710bef8f85fc/review.md#样板待核对项)。

**已运行基线**　[STM32 固件与 SDK 3.14](firmware/sample_c_stm32/index.md)已在 M400 / SkyPort V3 / E1 上启动应用。根 SDK 版本见[版本头文件](psdk_lib/include/dji_version.h)，E300 与旧 Wiki 记录见[云端历史快照](https://github.com/BearShang/Payload-SDK/tree/0e8c173ffe8c0228316b3167c04fdfb7a306304c/history)。

**资料**　查芯片参数或 E-Port 参考原理图时，直接打开 [datasheets/](datasheets/) 中的原件。GD32E508 手册的版本和本机路径见[板卡资料表](hardware/DJI-PSDK_v1.0/README.md#硬件资料)。
