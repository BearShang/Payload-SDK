---
title: STM32 UART 适配
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_uart.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_uart.c
source_hash: 5a3a82ffeb488fc9c51b941cb5280c5435fa5cb068d3409c7c0a3fdc968851e5
ingested_at: 2026-11-02
---

# STM32 UART 适配

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_uart.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

COMMUNICATION_UART_NUM=UART_NUM_3；HalUart_Init 的 SDK UART0 使用该物理串口，UART1 读写分支走 USBH_CDC。HalUart_GetDeviceInfo 返回 CP2102 VID/PID 10c4:ea60；GetStatus 对两个编号直接报告 true，不能当作实测连接。UART0 写分支没有设置 realLen；此处只记录实现，不修改。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `5a3a82ffeb488fc9c51b941cb5280c5435fa5cb068d3409c7c0a3fdc968851e5`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
