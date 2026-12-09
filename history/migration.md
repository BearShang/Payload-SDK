# 旧 Wiki 去向

## 记录沿革

2026-09-08 至 12-09 的来源身份、修订前后哈希、115 条摄取、查询及检查记录保存在[迁移基线](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/log.md)。9 月的 E300、11 月的 STM32 与 12 月的新板设计分开查阅。此后每轮的决定和停点进入所属主题，变更历史以该仓的 Git 提交为准。

## 逐页去向

基线提交 `c607fb0a72cbce53052dc96ffb29800d0928d3eb` 含 51 份 Markdown。下表左侧打开迁移前原文，右侧进入接手位置。可离线用 `git show c607fb0a:wiki/index.md` 读取旧页，替换冒号后的路径即可。

| 迁移前文件 | 接手位置 |
| --- | --- |
| [wiki/architecture/high-power-feasibility.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/architecture/high-power-feasibility.md) | [自制转接板申请高功率可行性评估](e300/interface.md#自制转接板申请高功率可行性评估) |
| [wiki/components/stm32-payload-board.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/components/stm32-payload-board.md) | [当前 STM32 载荷板与固件](../firmware/sample_c_stm32/baseline.md) |
| [wiki/experiments/e300-j10-console-trial-2026-09-08.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/experiments/e300-j10-console-trial-2026-09-08.md) | [E300 J10 控制台释放试验](e300/console.md#e300-j10-控制台释放试验) |
| [wiki/experiments/e300-runtime-console-detach-2026-09-08.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/experiments/e300-runtime-console-detach-2026-09-08.md) | [E300 运行期注销 ttyS0 控制台的最小适配](e300/console.md#e300-运行期注销-ttys0-控制台的最小适配) |
| [wiki/experiments/e300-usb-readonly-2026-09-08.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/experiments/e300-usb-readonly-2026-09-08.md) | [E300 作为 24 V 申请平台的只读验证](e300/interfaces.md#e300-作为-24-v-申请平台的只读验证) |
| [wiki/experiments/e300-usb-uart-2026-09-09.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/experiments/e300-usb-uart-2026-09-09.md) | [E300 J3 外置 USB 串口路线](e300/bridge.md#e300-j3-外置-usb-串口路线) |
| [wiki/experiments/gd32e508-psdk-port.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/experiments/gd32e508-psdk-port.md) | [GD32E508RET6 载荷通信与 24 V 申请的离线移植核查](../hardware/DJI-PSDK_v1.0/review.md#整图审查结论) |
| [wiki/experiments/keil-long-path-2026-11-02.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/experiments/keil-long-path-2026-11-02.md) | [Keil ARMCC 5 嵌套工程路径编译失败](../firmware/sample_c_stm32/build.md#历史构建) |
| [wiki/index.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/index.md) | [Payload-SDK Wiki](../index.md) |
| [wiki/log.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/log.md) | [操作日志](#记录沿革) |
| [wiki/project-overview.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/project-overview.md) | [项目概览](../reference/index.md) |
| [wiki/sources/custom-board-schematic.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/custom-board-schematic.md) | [自制转接板原理图](e300/interface.md#自制转接板原理图) |
| [wiki/sources/e300-driver-console-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-driver-console-record.md) | [E300 Device 驱动与串口控制台核查来源](e300/interfaces.md#e300-device-驱动与串口控制台核查来源) |
| [wiki/sources/e300-getty-masked-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-getty-masked-record.md) | [E300 串口登录停用后的回读来源](e300/console.md#e300-串口登录停用后的回读来源) |
| [wiki/sources/e300-identify-restart-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-identify-restart-record.md) | [E300 识别成功后的状态回调错误与重启观察](e300/console.md#e300-识别成功后的状态回调错误与重启观察) |
| [wiki/sources/e300-j10-uboot-trial-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-j10-uboot-trial-record.md) | [E300 J10 串口及 U-Boot 临时控制台试验来源](e300/console.md#e300-j10-串口及-u-boot-临时控制台试验来源) |
| [wiki/sources/e300-pc-baud-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-pc-baud-record.md) | [E300 与维护电脑三档波特率对照来源](e300/bridge.md#e300-与维护电脑三档波特率对照来源) |
| [wiki/sources/e300-psdk-core-trial-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-psdk-core-trial-record.md) | [E300 首次 PSDK 核心通信试验来源](e300/console.md#e300-首次-psdk-核心通信试验来源) |
| [wiki/sources/e300-psdk-replug-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-psdk-replug-record.md) | [J10 重插后的 PSDK 连接识别记录来源](e300/console.md#j10-重插后的-psdk-连接识别记录来源) |
| [wiki/sources/e300-resumed-restart-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-resumed-restart-record.md) | [E300 电脑配置后再接回的重启记录](e300/console.md#e300-电脑配置后再接回的重启记录) |
| [wiki/sources/e300-runtime-console-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-runtime-console-record.md) | [E300 运行期串口控制台注销记录来源](e300/console.md#e300-运行期串口控制台注销记录来源) |
| [wiki/sources/e300-uart-status-fix-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-uart-status-fix-record.md) | [E300 状态回调修正与零接收复测](e300/console.md#e300-状态回调修正与零接收复测) |
| [wiki/sources/e300-uart4-acpi-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-uart4-acpi-record.md) | [E300 UART4 的 ACPI 禁用状态与信号电平](e300/uart4.md#e300-uart4-的-acpi-禁用状态与信号电平) |
| [wiki/sources/e300-uart4-boot-trial-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-uart4-boot-trial-record.md) | [E300 UART4 临时启动的 DMA 错误与回滚](e300/uart4.md#e300-uart4-临时启动的-dma-错误与回滚) |
| [wiki/sources/e300-uart4-dma-audit-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-uart4-dma-audit-record.md) | [E300 UART4 实际内核 DMA 拒绝路径](e300/uart4.md#e300-uart4-实际内核-dma-拒绝路径) |
| [wiki/sources/e300-uart4-override-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-uart4-override-record.md) | [E300 UART4 最小覆盖表的离线准备](e300/uart4.md#e300-uart4-最小覆盖表的离线准备) |
| [wiki/sources/e300-uart4-preflight-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-uart4-preflight-record.md) | [E300 UART4 外置桥接链路启动前检查](e300/uart4.md#e300-uart4-外置桥接链路启动前检查) |
| [wiki/sources/e300-usb-connected-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-usb-connected-record.md) | [E300 接线后 USB 复查来源](e300/interfaces.md#e300-接线后-usb-复查来源) |
| [wiki/sources/e300-usb-readonly-record.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/e300-usb-readonly-record.md) | [E300 USB 只读探测来源](e300/interfaces.md#e300-usb-只读探测来源) |
| [wiki/sources/gd32-high-power-pin.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/gd32-high-power-pin.md) | [GD32 高功率 GPIO 示例](../reference/sdk.md#gd32-高功率-gpio-示例) |
| [wiki/sources/linux-usb-bulk-config.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/linux-usb-bulk-config.md) | [Linux USB Bulk 端点配置](../reference/sdk.md#linux-usb-bulk-端点配置) |
| [wiki/sources/linux-usb-bulk-implementation.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/linux-usb-bulk-implementation.md) | [Linux USB Bulk 适配实现](../reference/sdk.md#linux-usb-bulk-适配实现) |
| [wiki/sources/power-management-api.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/power-management-api.md) | [电源管理 API 声明](../reference/sdk.md#电源管理-api-声明) |
| [wiki/sources/power-management-sample.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/power-management-sample.md) | [高功率申请示例分支](../reference/sdk.md#高功率申请示例分支) |
| [wiki/sources/root-build-entry.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/root-build-entry.md) | [根构建入口的平台范围](../reference/sdk.md#根构建入口的平台范围) |
| [wiki/sources/sdk-version.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/sdk-version.md) | [本仓 SDK 版本声明](../reference/sdk.md#本仓-sdk-版本声明) |
| [wiki/sources/source-inventory.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/source-inventory.md) | [来源清单](#逐页去向) |
| [wiki/sources/stm32-application.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-application.md) | [STM32 应用初始化](../firmware/sample_c_stm32/evidence.md#stm32-应用初始化) |
| [wiki/sources/stm32-board-schematic.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-board-schematic.md) | [STM32 板原理图](../firmware/sample_c_stm32/evidence.md#stm32-板原理图) |
| [wiki/sources/stm32-config.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-config.md) | [STM32 模块开关](../firmware/sample_c_stm32/evidence.md#stm32-模块开关) |
| [wiki/sources/stm32-hal-i2c.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-hal-i2c.md) | [STM32 认证 I2C 适配](../firmware/sample_c_stm32/evidence.md#stm32-认证-i2c-适配) |
| [wiki/sources/stm32-hal-uart.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-hal-uart.md) | [STM32 UART 适配](../firmware/sample_c_stm32/evidence.md#stm32-uart-适配) |
| [wiki/sources/stm32-high-power-pin.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-high-power-pin.md) | [STM32 高功率引脚实现](../firmware/sample_c_stm32/evidence.md#stm32-高功率引脚实现) |
| [wiki/sources/stm32-keil-project.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-keil-project.md) | [STM32 Keil 工程依赖](../firmware/sample_c_stm32/evidence.md#stm32-keil-工程依赖) |
| [wiki/sources/stm32-link-layout.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-link-layout.md) | [STM32 应用链接布局](../firmware/sample_c_stm32/evidence.md#stm32-应用链接布局) |
| [wiki/sources/stm32-main.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-main.md) | [STM32 启动入口](../firmware/sample_c_stm32/evidence.md#stm32-启动入口) |
| [wiki/sources/stm32-power-sample.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-power-sample.md) | [STM32 电源管理示例](../firmware/sample_c_stm32/evidence.md#stm32-电源管理示例) |
| [wiki/sources/stm32-uart-config.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-uart-config.md) | [STM32 日志串口配置](../firmware/sample_c_stm32/evidence.md#stm32-日志串口配置) |
| [wiki/sources/stm32-uart-driver.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-uart-driver.md) | [STM32 串口驱动](../firmware/sample_c_stm32/evidence.md#stm32-串口驱动) |
| [wiki/sources/stm32-uart-msp.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-uart-msp.md) | [STM32 串口引脚](../firmware/sample_c_stm32/evidence.md#stm32-串口引脚) |
| [wiki/sources/stm32-widget-sample.md](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/wiki/sources/stm32-widget-sample.md) | [STM32 Widget 示例](../firmware/sample_c_stm32/evidence.md#stm32-widget-示例) |
