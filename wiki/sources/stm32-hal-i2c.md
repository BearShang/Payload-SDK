---
title: STM32 认证 I2C 适配
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_i2c.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_i2c.c
source_hash: 9833a65d08839a1b41c9af28b2ad105e214fde9a8f6fae5f3021f4737dd76329
ingested_at: 2026-11-02
---

# STM32 认证 I2C 适配

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_i2c.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

HalI2c_Init 使用 I2C1，PB6=SCL、PB7=SDA，PB5=复位；复位拉低 50 ms、拉高等待 100 ms。收发使用传入地址左移一位，超时 50 ms。图中 U35 网络与这些宏对应，不能证明认证芯片已装配或绑定。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `9833a65d08839a1b41c9af28b2ad105e214fde9a8f6fae5f3021f4737dd76329`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
