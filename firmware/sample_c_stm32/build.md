# STM32 离线构建

此次迁移后，使用 Keil ARMCC 5.06 update 3（build 300）对 mdk_app（SDK 3.14）和 mdk_bootloader（根 SDK）分别执行 Rebuild。两个目标均为 0 错误、0 警告，未连接设备。下文的旧路径和命令用于重现当时的工作目录。

## 检出路径

建议把仓库检出到较短的路径，例如 `C:\src\Payload-SDK`。Keil 5 / ARMCC 5.06 在本次深目录检出中将工程目录、七级 `..\` 和 SDK 头文件名拼为 260 个字符，报 #5 找不到实际存在的头文件。可把整个父仓根目录映射到空闲盘符，从短路径打开同一工程；使用完毕后解除本次映射。

## 历史构建

### 后续纠正：用户实际指定的 sample_c_stm32 工程

用户随后明确目标为 `samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx`。此前验证的是另一份工程，不能把下文历史短路径结果当作此工程的修复。当前目标无需 P: 映射。

2026-11-02 从用户给出的原始绝对路径完整 Rebuild，复现 1 错误、5 警告：失败日志（本机归档，原路径 `test/raw/keil-stm32-version-mismatch-2026-11-02.log`）。`test_flight_control.c:1826` 的 `T_DjiFtsPwmEscTriggerStatus` 未定义，另有旧接口隐式声明等警告。

根因是版本混用：该示例文件 Git blob 为 `9cef6b8adacb8fa8a64c07a2642a88b99d3ac678`，与 Git HEAD 中原嵌套 3.14 示例相同；工程却引用根目录 `psdk_lib`（`dji_version.h` 为 3.16.0 build 2338）。原嵌套 SDK 头文件版本为 3.14.0 build 2296，包含示例所调用的旧接口；两份 ARMCC 静态库 SHA-256 亦不同。

修复仅修改[目标工程](platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx)内 36 处 SDK 路径引用，统一指向仓库内 `xianyumaijia/Payload-SDK-release-v3.14.0/psdk_lib` 的 include、头文件条目和静态库，保留 STM32 示例源码。校验这些文件均存在，工程差异仅为路径替换。

再次从原绝对路径完整 Rebuild：进程退出码 0，0 Error(s)、0 Warning(s)，生成 `Objects/mdk_app.axf`；成功日志（本机归档，原路径 `test/raw/keil-stm32-version-fixed-2026-11-02.log`）。未烧录或运行硬件。此工程目前依赖该嵌套 3.14 SDK 目录，迁移时须一并保留。

### 历史：另一份嵌套工程的路径问题

2026-11-02 本机编译验证，适用嵌套副本 Payload-SDK-release-v3.14.0、STM32F4 discovery、mdk_app、ARMCC V5.06 update 3 (build 300)。仅验证编译链接，未烧录或运行硬件。

### 证据与结论

- [资源数组源文件（基线）](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/xianyumaijia/Payload-SDK-release-v3.14.0/samples/sample_c/module_sample/widget_interaction_test/file_binary_array_list_en.c) 第 29 行引用 `widget_file_c/en_big_screen/icon_button1_png.h`。文件存在，但从原工程目录用相对源文件路径执行 ARMCC `-E`，复现 error #5，退出码 1。
- 原工作目录加相对路径、未折叠 `..` 的首个头文件路径长 260 字符；规范化绝对路径实际为 192 字符。改用规范化绝对源文件路径和 SDK include 路径，预处理退出码 0。映射短盘符后，用原相对参数预处理同样退出码 0，支持路径长度触发该问题。
- [工程文件（基线）](https://github.com/BearShang/Payload-SDK/blob/c607fb0a72cbce53052dc96ffb29800d0928d3eb/xianyumaijia/Payload-SDK-release-v3.14.0/samples/sample_c/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx) 同时编译 `widget/` 和 `widget_interaction_test/` 下的 `file_binary_array_list_en.c`，对象名自动改为 `_1.o` 是正常消歧提示，不应据此删除模块。

### 处理与验证

在仓库根目录运行以下 PowerShell 命令；先确认 P: 空闲。本次已经创建该映射，勿重复覆盖其他映射。

```powershell
subst P: "$((Get-Location).Path)\xianyumaijia\Payload-SDK-release-v3.14.0"
```

从 `P:\samples\sample_c\platform\rtos_freertos\stm32f4_discovery\project\mdk\mdk_app.uvprojx` 打开并编译。映射指向原文件，没有复制或修改 SDK 源码；系统重启后可能需要重新建立映射。

短路径首次 Rebuild 消除了缺头文件错误，但出现 5 处对象文件写入错误（Invalid argument），原因尚未确定。随后 Build 重编失败文件并链接，结果 0 Error(s)、0 Warning(s)，Code=251768、RO-data=87744、RW-data=17624、ZI-data=113800。

本次保留首次 Rebuild 日志（本机归档，原路径 `test/raw/keil-short-path-rebuild-2026-11-02.log`）和补编成功日志（本机归档，原路径 `test/raw/keil-short-path-build-2026-11-02.log`）作为实验原始记录；未复制构建产物进 Wiki。原长路径未改变，从原路径重新打开仍可能复现。该验证不代表其他编译器版本、平台或硬件验证完成。
