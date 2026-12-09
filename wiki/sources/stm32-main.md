---
title: STM32 启动入口
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/main.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/main.c
source_hash: bf079aeb9d32ee33fbb5aa8494317c5c7245f6a31fe9accfb43ce540193c9701
ingested_at: 2026-11-02
---

# STM32 启动入口

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/main.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

main：HAL_Init、SystemClock_Config、创建 StartTask/MonitorTask 后启动 FreeRTOS。SystemClock_Config 实际 PLLM=4、PLLN=168、PLLP=2；结合图纸 8 MHz 得到设计目标 168 MHz。注释的 PLL_N=336 与代码不同，以实现为准；两处时钟错误处理调用被注释，未验证启动行为。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `bf079aeb9d32ee33fbb5aa8494317c5c7245f6a31fe9accfb43ce540193c9701`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
