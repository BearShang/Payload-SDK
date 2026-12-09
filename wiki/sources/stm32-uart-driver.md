---
title: STM32 串口驱动
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.c
source_hash: 69668a8646ecac915c44fe07c6a68b0e6d2c25f575a501125c6db759d955f533
ingested_at: 2026-11-02
---

# STM32 串口驱动

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

UART_Init 根据 UART_NUM_1/2/3 选择 USART1/2/3，波特率由调用参数提供；UART_Read/Write 使用环形缓存，USARTx_IRQHandler 处理收发。本次聚焦初始化、读写和中断结构，未完成并发、溢出及错误路径审计。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `69668a8646ecac915c44fe07c6a68b0e6d2c25f575a501125c6db759d955f533`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
