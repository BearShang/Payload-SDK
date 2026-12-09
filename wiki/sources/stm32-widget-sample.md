---
title: STM32 Widget 示例
type: source
status: draft
updated: 2026-11-02
sources:
  - samples/sample_c_stm32/module_sample/widget/test_widget.c
tags:
  - source
  - stm32
source_path: samples/sample_c_stm32/module_sample/widget/test_widget.c
source_hash: 9d174a1df9a374d22ff558c08880abe4b6b431e071711f791c82496206886057
ingested_at: 2026-11-02
---

# STM32 Widget 示例

## 来源身份与范围

[原始文件](../../samples/sample_c_stm32/module_sample/widget/test_widget.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

## 证据地图与结论

DjiTest_WidgetStartService 注册资源与回调。DjiTest_WidgetTask 每 200 ms 更新浮窗时间与日志；SetWidgetValue 记录日志并保存 s_widgetValueList，GetWidgetValue 读回。此回调没有 PWM 驱动操作；图纸 H2/H3/H4 有 PWM 标号不等于该 UI 已实现舵机控制。

## 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

## 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `9d174a1df9a374d22ff558c08880abe4b6b431e071711f791c82496206886057`。

## 相关页面

- [[wiki/components/stm32-payload-board|当前 STM32 板与固件]]
- [[wiki/sources/source-inventory|来源清单]]
