---
title: STM32 模块开关
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/dji_sdk_config.h
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/dji_sdk_config.h
source_hash: 13a31b9f1fc29c9064551fa7445b54b327e3f956bb642761e89d949dc1cff9e7
ingested_at: 2026-11-02
---

# STM32 模块开关

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/dji_sdk_config.h)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

当前启用 CONFIG_MODULE_SAMPLE_WIDGET_ON；POWER_MANAGEMENT、UPGRADE 等示例开关被注释。应用固件版本宏为 1.33.88.99，是应用声明，不是 SDK 版本或已刷写版本。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `13a31b9f1fc29c9064551fa7445b54b327e3f956bb642761e89d949dc1cff9e7`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
