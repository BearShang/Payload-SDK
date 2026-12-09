---
title: STM32 高功率引脚实现
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/apply_high_power.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/apply_high_power.c
source_hash: 4605c707580aeb0c8f80d8fc42575eca0e3fd09d58f5bdb8f15105bb3aa5069d
ingested_at: 2026-11-02
---

# STM32 高功率引脚实现

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/apply_high_power.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

DjiTest_HighPowerApplyPinInit 配置 PD1、推挽输出、下拉；注释称 input floating 与实现不符。DjiTest_WriteHighPowerApplyPin 将 RESET/SET 映射为 GPIO 电平。未给 GPIO_InitStructure.Speed 赋值；未在本次修复。原理图 PD1 无外接网络，缺少完整请求链路证据。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `4605c707580aeb0c8f80d8fc42575eca0e3fd09d58f5bdb8f15105bb3aa5069d`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
