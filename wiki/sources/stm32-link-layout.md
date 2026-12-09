---
title: STM32 应用链接布局
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.sct
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.sct
source_hash: 7cff0044db031f8bbed17c22704cbe477e2dfe3726ccf7e1903d071111554237
ingested_at: 2026-11-02
---

# STM32 应用链接布局

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.sct)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

LR_IROM1/ER_IROM1 起点 0x08010000、长度 0x00070000；RW_IRAM1 为 0x20000000/0x00020000。CCMRAM 区域写为 0x10000000/0x00400000，仅记录脚本字面值，不认定它是芯片实际容量。启动加载、bootloader 和向量表配套尚待核查，不能据此直接生成烧录步骤。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `7cff0044db031f8bbed17c22704cbe477e2dfe3726ccf7e1903d071111554237`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
