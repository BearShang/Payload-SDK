---
title: STM32 Keil 工程依赖
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx
source_hash: 6d0aa179355495e590b3a40bdd5d5287b7c518020d562f899bebbf0e0b63636d
ingested_at: 2026-11-02
---

# STM32 Keil 工程依赖

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

目标 STM32F407VGTx，定义 USE_HAL_DRIVER、STM32F407xx、SYSTEM_ARCH_RTOS=1。另外 MiscControls 第 340 行指定 HSE_VALUE=8000000、USE_BOOTLOADER=1、USE_USB_HOST_UART=1；这些宏不在 Define 字段中。SDK include 和静态库路径指向 xianyumaijia/Payload-SDK-release-v3.14.0/psdk_lib，不能因固件已导出而删除该依赖。此处记录此前修复后的文件状态，未重新编译；历史构建记录见编译验证页。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `6d0aa179355495e590b3a40bdd5d5287b7c518020d562f899bebbf0e0b63636d`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]

## 2026-11-02 查询补充

回查 USART2 无输出时补充 MiscControls 编译宏，来源文件未修改；补充范围包括启动偏移及 USB Host 路径，不宣称运行已通过。
