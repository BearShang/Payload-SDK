# STM32 固件

这份 STM32F407 工程是已运行基线。2026-12-08，M400 / SkyPort V3 / E1 上应用启动成功，单次 24 V 请求返回 0。该条记录缺少 XT30 电压实测值。核对当时设备、通信和读数范围，见[运行记录](baseline.md)。

| 使用场景 | 打开位置 |
| --- | --- |
| 复建应用 | [mdk_app](platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx)，使用父仓 `xianyumaijia/Payload-SDK-release-v3.14.0/psdk_lib` |
| 复建引导程序 | [mdk_bootloader](platform/rtos_freertos/stm32f4_discovery/project/mdk_bootloader/mdk_bootloader.uvprojx)，工程引用父仓根 `psdk_lib` |
| 比对编译结果和路径问题 | [离线构建记录](build.md) |
| 核对 STM32 引脚、模块开关和适配层 | [图纸与源码依据](evidence.md) |
| 切回当前板卡 | [DJI-PSDK_v1.0](../../hardware/DJI-PSDK_v1.0/index.md) |

**本机应用身份。** 全新检出使用[空值配置](platform/rtos_freertos/stm32f4_discovery/application/defaults/dji_sdk_app_info.h)完成离线构建。需要使用自己的应用身份时，在同一 `application/` 目录下新建 `dji_sdk_app_info.h`，以空值配置为模板填写。编译器优先使用这个本地文件，Git 忽略它。旧记录里的 `samples/sample_c_stm32/` 是迁移前的位置。
