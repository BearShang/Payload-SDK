---
title: STM32 应用初始化
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/application.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/application.c
source_hash: 6e872cc0cb07a716fdd494982ef0caba22890cfa769cac6c6c1992cee76e82b4
ingested_at: 2026-11-02
---

# STM32 应用初始化

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/application.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

DjiUser_StartTask 注册 OSAL、UART、I2C、日志，填入应用信息后调用 DjiCore_Init、GetBaseInfo，按配置启动模块，最后 DjiCore_ApplicationStart。高功率回调注册与 StartService 受 CONFIG_MODULE_SAMPLE_POWER_MANAGEMENT_ON 控制；Widget 受对应宏控制。凭据字段不摘录。读取启动与模块分支，非运行结果。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `6e872cc0cb07a716fdd494982ef0caba22890cfa769cac6c6c1992cee76e82b4`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
