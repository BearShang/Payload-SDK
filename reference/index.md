# 工程参考

- 核对版本、API 或示例范围时，先查 [SDK 版本与接口依据](sdk.md)。根包是 3.16.0（build 2338），[版本头文件](../psdk_lib/include/dji_version.h)给出编译期声明，根 [CMake 入口](../CMakeLists.txt)记录构建平台。
- 对照已运行固件时，使用 [STM32 基线](../firmware/sample_c_stm32/index.md)。新板设计问题从[板卡入口](../hardware/DJI-PSDK_v1.0/index.md)进入，芯片手册按板卡 README 中的版本在本机查阅。
- 回溯旧接线、核心初始化或重启问题时，使用 [E300 历史路线](../history/e300/index.md)。独立参考仓位于本机 `test/m400_power/`，不随本项目克隆。
- 追溯旧结论、资料指纹、操作日志时，查[旧 Wiki 逐页去向](../history/migration.md)。知识库的原始构想见 [LLM Wiki](../LLM%20Wiki.md)。

旧来源清单中的 39 个文件均保留登记指纹。迁移时复核到三处内容漂移，见 [STM32 源码核对](../firmware/sample_c_stm32/evidence.md)。未逐项审阅的原厂库、资料包和其他样例继续按待查处理。
