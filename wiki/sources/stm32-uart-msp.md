---
title: STM32 串口引脚
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/stm32f4xx_hal_msp.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/stm32f4xx_hal_msp.c
source_hash: 00f330f0d11a260709a966a553a561bd7bb03b3252f7d9c905e2f4285bcf8493
ingested_at: 2026-11-02
---

# STM32 串口引脚

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/stm32f4xx_hal_msp.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

USART2_TX/RX 宏为 PA2/PA3；USART3_TX/RX 宏为 PB10/PB11，AF7。HAL_UART_MspInit 配置时钟、GPIO 与中断。结合图纸 PB10 网络名 USART3_RX 指向桥接器接收端，不应把网络名当 MCU 引脚功能。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `00f330f0d11a260709a966a553a561bd7bb03b3252f7d9c905e2f4285bcf8493`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
