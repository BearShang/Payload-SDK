---
title: STM32 日志串口配置
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.h
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.h
source_hash: 0ccbb62ff68d8e53c6f861c28e0d243b758de1491c4aacc6851a8e015dc123e6
ingested_at: 2026-11-02
---

# STM32 日志串口配置

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.h)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

启用 USING_UART_PORT_1/2/3，DJI_CONSOLE_UART_NUM=UART_NUM_2，DJI_CONSOLE_UART_BAUD=921600；这是日志口设置，不能据此断言飞机通信口固定为同一速率。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `0ccbb62ff68d8e53c6f861c28e0d243b758de1491c4aacc6851a8e015dc123e6`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
