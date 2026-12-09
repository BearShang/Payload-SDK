---
title: STM32 电源管理示例
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/module_sample/power_management/test_power_management.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/module_sample/power_management/test_power_management.c
source_hash: e90cb2e24335c8702ef560849b9a6df044d7a139bb84f3e7549481a6ad4dac4d
ingested_at: 2026-11-02
---

# STM32 电源管理示例

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/module_sample/power_management/test_power_management.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

DjiTest_PowerManagementStartService 初始化电源模块并读取飞机信息；SkyPort V2/X-Port/SkyPort V3/E-Port V2 排线或 FC30 条件进入高功率分支。SkyPort V3 和 E-Port V2 排线分支选择 E_DJI_HIGH_POWER_VOLTAGE_17V，调用 ApplyHighPowerSyncV2；其他条件分支用 ApplyHighPowerSync。当前配置并未启用该服务。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `e90cb2e24335c8702ef560849b9a6df044d7a139bb84f3e7549481a6ad4dac4d`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
