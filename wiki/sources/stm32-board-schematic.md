---
title: STM32 板原理图
type: source
status: draft
updated: 2026-11-02
sources:
  - hardware/SCH_PSDK_STM32_2026-11-02.pdf
tags:
  - source
  - stm32
source_path: hardware/SCH_PSDK_STM32_2026-11-02.pdf
source_hash: 0b4287ce813ca35261b45cd93af6a159c354ad8c3e55f3afcce29c7781bf126d
ingested_at: 2026-11-02
---

# STM32 板原理图

## 来源身份与范围

[原始文件](../../hardware/SCH_PSDK_STM32_2026-11-02.pdf)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

第 1 页全图及 CN2、U4 放大视觉复核。图签 PSDK_STM32 / Board1 / V1.0，图内日期 2026-10-10；文件导出日期不代表硬件修订日期。U4 标注 STM32F407VGT6，X2 为 8 MHz。CN2 标注 E-Port V2 (M400)，12 经 22 Ω 到 USB_DP、13 经 22 Ω 到 USB_DM；U27 为 CP2102-GM。U4 PB10 接 USART3_RX 网络、PB11 接 USART3_TX 网络，网络名需结合 U27 的 RXD/TXD 理解，不能仅看 TX/RX 字样判断 MCU 方向。U4 PA2/PA3 到 USART2_TX/RX，U33 为日志接口；U35 标注 DJI_SDKCC，IIC_SCL/SDA/NRST 到 PB6/PB7/PB5。U4 PD1（82 脚）未画出外接网络，不能证明高功率回调接到飞机。图上 U31/U32 标注 TPS5430DDAR、5 V 输出，U16 标注 TEB/70433DBVR、3.3 V 输出；仅记录图示意图，不评估额定功率。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `0b4287ce813ca35261b45cd93af6a159c354ad8c3e55f3afcce29c7781bf126d`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
