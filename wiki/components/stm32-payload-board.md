---
title: 当前 STM32 载荷板与固件
type: component
status: draft
updated: 2026-11-02
sources:
  - test/raw/stm32-uart3-counters-2026-11-02.json
  - test/raw/stm32-uart-identification-2026-11-02.json
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/flash_if.h
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/bootloader/main.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk_bootloader/mdk_bootloader.uvprojx
  - test/raw/stm32-boot-readback-2026-11-02.json
  - hardware/SCH_PSDK_STM32_2026-11-02.pdf
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/system_stm32f4xx.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/main.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/application.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/dji_sdk_config.h
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_uart.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.h
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/stm32f4xx_hal_msp.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/hal/hal_i2c.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/drivers/BSP/apply_high_power.c
  - samples/sample_c_stm32/module_sample/power_management/test_power_management.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.sct
  - samples/sample_c_stm32/module_sample/widget/test_widget.c
tags:
  - stm32
  - payload-sdk
---

# 当前 STM32 载荷板与固件

## 适用范围

2026-11-02 用户明确采用 [新板原理图](../../hardware/SCH_PSDK_STM32_2026-11-02.pdf) 和 [STM32 固件](../../samples/sample_c_stm32/)，其余资料已归档。用户说明两者均从 [xianyumaijia](../../xianyumaijia/) 导出。本批没有逐字节比对整个卖家包，也不把该目录名视为官方发布证明。

旧 E300、旧转接板和高功率试验保留为历史；其跳帽、线序、24 V 验收目标与成功记录均不能直接套用到新板。用户随后报告已烧录刚才编译的 sample_c_stm32，连接 M400 后 VCC 实测仍为 13.7 V；这是用户报告，尚无烧录回读或运行日志证明 SDK 初始化及认证绑定状态。

## 2026-11-02 用户实测记录

- 用户原话：“连接了M400飞机，实测VCC电压依旧13.7V”。随后确认：“已烧录刚才编译的 sample_c_stm32”。按本轮当前板卡上下文登记，不套用旧 E300 测试结果。
- 测量值为 VCC 13.7 V；具体测点、参考地、仪表精度、负载、连接的飞机接口/转接件、测量时刻和稳定性尚未提供，不扩展为这些条件已核实。
- 回查 dji_sdk_config.h 第 37 行，CONFIG_MODULE_SAMPLE_POWER_MANAGEMENT_ON 仍被注释，文件 SHA-256 与摄取登记一致。application.c 第 200–215 行的回调注册和电源服务启动受该宏控制。因此依据当前工程配置，本次编译固件没有启用这条高功率申请路径；13.7 V 不能被记作“一次高功率申请失败”。
- 即使后续启用，test_power_management.c 的 V2 分支当前选择 17 V，并非 24 V；PD1 请求链路缺口仍未解决。没有修改开关、申请值或 GPIO，没有执行设备操作。
- 待查：启动日志中的核心初始化/认证状态，以及实物请求网络。尚无足够证据将电压现象归因于板卡损坏、绑定失败或 M400 拒绝请求。

## 2026-11-02 USART2 无数据报告

用户随后报告“USART2没有数据”，进一步说明用 Keil 烧录 mdk_app.axf，“应该没有同时烧录 bootloader”；COM12、921600 始终未收到字节，示波器也验证无信号。具体探测点、完整串口参数及擦除范围仍未知；没有用本地工具访问设备。

- 回查 uart.h、uart.c 的 UART_NUM_2 分支及 stm32f4xx_hal_msp.c：日志口为 USART2，PA2 TX / PA3 RX，921600、8 数据位、1 停止位、无校验、无硬件流控。图纸对应 U33；须区分另一个也标注控制台的 USART1/U34 接口。
- mdk_app.uvprojx 第 340 行 MiscControls 另有 `-DHSE_VALUE=8000000 -DUSE_BOOTLOADER=1 -DUSE_USB_HOST_UART=1`，不能仅检查 Define 字段得出宏未启用。system_stm32f4xx.c 的 SystemInit 依 USE_BOOTLOADER 将 VTOR 设到 0x08010000，与应用链接布局一致。
- application.c 先初始化日志 UART，随后进入已启用的 MX_USB_HOST_Init 与 2000 ms 等待，再注册平台和日志回调。UART 初始化本身不发送启动标记，未见字节不能定位阻塞阶段。
- 应用按 0x08010000 布局；用户已说明使用 Keil 烧录 AXF，但擦除范围及板上 bootloader 状态仍未知。“本次未烧 bootloader”不等于板上不存在旧 bootloader。
- 只读解析现有 Objects/mdk_app.axf（构建产物未复制到 Wiki）：SHA-256 `f0054070f3b84542b4d12e82240ac788a3a6cacde2056b38fcff3833bed519d6`，唯一 PT_LOAD 段物理地址 0x08010000，文件长度 0x53378；应用向量表头两字为初始 MSP=0x2001CCA0、Reset=0x08010255。该文件不包含 0x08000000 的 bootloader；文件检查不等于板上回读。
- 下一步应只读核对板上 0x08000000 和 0x08010000 各前 8 字节，并记录 PC；不预先擦除、补刷 bootloader 或改链接地址。全 FF/全 00 或异常启动入口将支持启动链路问题；存在合理向量仍不能证明 bootloader 能跳转或应用能正常运行。

## 2026-11-02 调试器回读：应用已写入，但引导区为空

用户确认 PA2 与 U33 TX 都已用示波器测量，无信号，并授权连接现有调试器检查。识别到 AT-Link 的 CMSIS-DAP 和 COM3 虚拟串口；以 attach、不复位、不暂停方式读取，auto_unlock=false、resume_on_disconnect=false。没有执行固件写入或设备控制代码。

[原始观察与比对摘要](../../test/raw/stm32-boot-readback-2026-11-02.json)，SHA-256 `e8c01cf0786d21425df1c743b524c6727f98018fe167078867c79954d0f74c33`：

| 检查 | 结果 | 含义 |
| --- | --- | --- |
| 0x08000000–0x0800FFFF | 65,536 字节全部为 FF | 当前应用布局预留的引导区为空 |
| 0x00000000 启动别名 | 前两字均 FFFFFFFF | 当前启动映射处没有有效初始栈/复位向量 |
| 0x08010000 应用加载段 | 340,856 字节与本地 AXF 逐字节一致 | 应用加载内容写入正确；不证明运行正确 |
| 应用前两字 | 2001CCA0、08010255 | 与本地应用初始栈/复位向量一致 |
| CPU 状态 | 两次 attach 前后均 LOCKUP | 当前 CPU 没有正常执行应用 |
| VTOR | 00000000 | 未处于应用设置的 0x08010000 向量表状态 |
| CFSR / HFSR | 00000001 / 40000000 | 保留故障状态原值，未清除 |
| COM3 | 921600、8N1、无流控，5 秒 0 字节 | 仅被动监听，发送 0 字节；不独立证明该虚拟串口接线正确 |

应用加载段读回 SHA-256 为 `963ec718929e5e5be49e8a3adee39d1b9c6cec11e08686d3fea880757804d407`，与 AXF 对应段一致。USART2 的前四个寄存器读值均为 0；综合空启动向量、LOCKUP 和未切换的 VTOR，当前无串口输出的启动阻塞已定位：仅写入了依赖 bootloader 的偏移应用，引导区没有启动程序。此前“是否保留旧 bootloader 未知”的状态已由本次回读解决；不能追溯断言是哪次擦除造成。

修复尚未实施。后续需选择并验证匹配的 bootloader，或将应用链接地址与向量表同时改为独立启动布局；不能只把现有 AXF 换地址烧录。应用初始化、认证与高功率链路仍待启动修复后验证。调试会话和 COM3 均已关闭，CPU 保留原 LOCKUP 状态，未为测试主动运行它。

## 2026-11-02 Bootloader 配套核查（尚未烧录）

用户询问是否编译并烧录 project/mdk_bootloader/mdk_bootloader.uvprojx 即可。静态核对结果：

- 工程目标 STM32F407VGTx、HSE_VALUE=8000000，起始地址 0x08000000；bootloader/main.c 的 PsdkUser_StartTask 根据 APPLICATION_ADDRESS 读应用栈与复位地址后跳转。flash_if.h 将 APPLICATION_ADDRESS 定义为 Sector 4，即 0x08010000，与现有应用配套。
- 工程输出名是 psdk_demo，成功构建的目标是 Objects/psdk_demo.axf。当前目录上一份 psdk_demo.build_log.htm（2026-11-02 10:36）记录 L6449E 对象文件写入错误、1 Error、Target not created；本次没有重新编译，不能把这份旧记录当新尝试结果。
- 工程 IROM 容量设置为 0x100000，并没有强制限制在引导区。须核对新构建加载段不覆盖 0x08010000 应用区；flash_if.h 还将 0x08008000–0x0800FFFF 划为参数区，完整布局复核须同时保留该区域。
- 工程当前头文件引用根 psdk_lib/include，不是应用工程使用的卖家包 3.14 路径；版本适配尚未做构建验证，不直接认定必然不兼容。
- 补烧应保留已验证的应用区，仅擦除实际需要的引导扇区；若执行整片擦除，必须重新写入应用。烧录后还需回读两个入口并验证进入应用和日志输出，不能仅凭下载成功判定修复完成。电源管理关闭问题独立存在。

## 2026-11-02 新 Bootloader 构建与下载设置核对

用户报告编译通过并提供 CMSIS-DAP Flash Download 截图：Erase Sectors 选中，Program/Verify 勾选，Reset and Run 未勾选。此时用户尚未报告完成烧录。

本地只读核查新 Objects/psdk_demo.axf：唯一加载段为 0x08000000–0x080051A7，共 20,904 字节；初始栈 0x20019ED8、复位向量 0x08000255。新日志为 0 Error(s)、0 Warning(s)。这覆盖此前旧日志失败状态，但不抹去旧记录。

该加载段落在 Flash Sector 0/1 内，不覆盖 0x08008000 参数区或 0x08010000 应用区。按截图的按扇区擦除、编程并校验设置，可下载当前 bootloader；Reset and Run 未选，下载成功后仍需复位启动并核查日志。截图中算法的整片地址范围不是整片擦除选择。尚未宣称烧录、跳转或 SDK 初始化已通过。

## 2026-11-02 下载失败：Debug 与 Flash 驱动选择不一致

用户提供下载报错截图：No ST-LINK detected、Cannot enter Debug Mode、Flash Download failed - Target DLL has been cancelled；CMSIS-DAP Settings 同时可以读到 ARM CoreSight SW-DP。故这些现象并不矛盾：两个入口使用的驱动不同。

只读检查当前 bootloader 工程：uvoptx 的 DebugOpt/pMon 是 BIN/CMSIS_AGDI.dll；uvprojx 的 Utilities/bUseTDR=0，Flash2 仍是 STLink/ST-LINKIII-KEIL_SWO.dll。当前 Flash 下载配置未沿用已选中的 CMSIS-DAP 调试驱动，而是在调用 ST-LINK。这直接对应 No ST-LINK detected，不能归因于前面正确的 Erase Sectors 选择。

修正入口：Options for Target → Utilities，选择 Use Target Driver for Flash Programming，并勾选 Use Debug Driver，让下载沿用 Debug 页的 CMSIS-DAP。保留已确认的按扇区擦除、Program 和 Verify。无需因此重编译。尚未代用户修改设置或重新下载，不宣称本轮写入成功。

[Keil 官方 Utilities 说明](https://www.keil.com/support/man/docs/uv4cl/uv4cl_dg_flashutil.htm)（2026-11-02 核查）说明 Use Debug Driver 会沿用 Debug 页驱动；勾选后旧 Flash 驱动名称可能仍灰显，但不再使用。前一轮只确认了擦除选项及 AXF 地址范围，没有确认此处的独立驱动选择，本轮补齐。

## 2026-11-02 应用已运行，UART0 识别失败

用户补烧操作后报告收到日志并释放 COM12，随后自行复位。助手只做串口被动读取和 SWD attach 状态读取，没有复位、暂停、下载或向串口发送字节。[现场记录](../../test/raw/stm32-uart-identification-2026-11-02.json)，SHA-256 `ad0ea5fad165f879226352ff099c766eebad0d63ed15dd1e33386d7edf49c9f2`。

- COM12 枚举为 CH340，使用 921600/8N1、无流控、DTR/RTS=false。首次 15.03 秒收到 0 字节；不能仅凭此断言程序停止。
- 随后两次 SWD 状态均 RUNNING，VTOR=0x08010000，USART3 BRR=0x2A、CR1=0x202C，GPIOB MODER=0x00A00295、AFRH=0x00007700；说明应用向量表及 USART3 配置已经建立。当前 ELF 没有可用的目标变量符号，未读取收发缓存计数，不虚构接收量。
- 用户复位后的 30.13 秒监听收到 1998 字节，保留设备时间 11.885–37.165 秒共 9 条 UART0 识别失败日志，间隔约 3.16 秒。没有捕获复位瞬间的完整开头，不能称为完整启动日志。
- `Try identify UART0 connection failed` 中 UART0 是 SDK 逻辑编号；hal_uart.c 的 COMMUNICATION_UART_NUM=UART_NUM_3，对应 USART3/PB10 TX、PB11 RX，区别于日志 USART2/PA2、PA3。现有日志不证明飞机识别成功，也不能据此归因于认证绑定或高功率申请。
- 旧“空引导区 / LOCKUP / USART2 无输出”是补烧前历史。现已确认应用能运行和输出日志，当前待查的是飞机通信识别链路。具体板端与飞机侧接口路径已向用户询问，待确认后按实际链路定位。

后续 45.10 秒监听收到 1315 字节：设备时间 59.285、62.445、65.605、68.765 秒继续识别失败；68.765 秒报 UART0 connection timeout，68.766 秒报 Access adapter init error, stat:225 和 DjiUser_StartTask:184 core init error。这里的 68.765 秒是设备日志时间，不推算为完整单次识别耗时。

application.c 的 DjiCore_Init 失败分支记录 core init error 后 goto out，out 调用 vTaskDelete(xTaskGetCurrentTaskHandle())；结合日志解释了“发一段时间后不再输出”的现象。没有证据表明此时整颗 MCU 停机或串口再次损坏。失败发生在核心识别阶段，尚未进入高功率申请。

所有串口会话结束关闭，未为继续读取而主动复位。尚未修改 UART 适配或申请电压。

## 2026-11-02 确认 SkyPort V3 路径与 USART3 零接收

用户确认实际接法为：新板 CN2 同轴口 → SkyPort V3 → M400 E1。图纸上 CN2 的 E-Port V2 (M400) 标注不替代现场转接件身份；当前按 SkyPort V3 路径记录。

[USART3 计数回读](../../test/raw/stm32-uart3-counters-2026-11-02.json)，SHA-256 `13b002b9eb70c204088f3c3f6554f4da19a270c93d9d6d24818499f44f8ddf8e`。此前 AXF 无变量符号，本轮改用同次构建的 build/mdk_app.map，核对 AXF 哈希、时间、复位向量及板上应用向量后读取变量；没有使用 2025 年旧 buildmdk_app.map。

两次相隔 2 秒的只读 attach：CPU 均 RUNNING，s_isApplicationStart=false。RX 容量 8192，读写索引均 0，最高排队字节 0，丢失字节 0；TX 容量 2048，读写索引均 95，最高排队字节 20，丢失字节 0。

依据 uart.c 的接收中断会在入队后更新最高占用，当前驱动未记录接收字节；TX 有入队并被取走的迹象，不把索引 95 当累计发送总量，也不据此声称引脚或飞机端确已收到。状态支持先排查无回包路径，不能直接认定波特率、CP2102 损坏、USB 枚举失败或认证绑定问题。

图纸第 1 页与 MSP 定义对应：MCU PB10（USART3 TX，网络名 USART3_RX）→ U27 RXD；U27 TXD → MCU PB11（USART3 RX，网络名 USART3_TX）。下一步在复位后的识别窗口用示波器对比 PB10/PB11：若 MCU 发送脚有活动而接收脚无活动，再沿 U27 TXD 与飞机侧 USB/供电路径定位。尚未取得这两个脚的新波形，不改变接线或高功率请求配置。

## 板卡与固件证据对应

| 功能 | 图纸第 1 页 | 固件证据及边界 |
| --- | --- | --- |
| MCU / 时钟 | U4 STM32F407VGT6，X2 8 MHz | [[wiki/sources/stm32-main|main.c]] 的 PLL 配置对应设计目标 168 MHz；未实测 |
| 飞机通信 | CN2 USB_DP/DM → U27 CP2102；U4 PB10/PB11 接其 UART 网络 | [[wiki/sources/stm32-hal-uart|HAL UART]] 将 SDK UART0 映射 USART3；[[wiki/sources/stm32-uart-msp|MSP]] 为 PB10 TX/PB11 RX。图中 USART3_RX/TX 是网络名称，须沿 U27 收发方向理解 |
| 日志 | U4 PA2/PA3 → U33 | [[wiki/sources/stm32-uart-config|uart.h]]：USART2、921600，不是飞机端速率实测 |
| 认证接口 | U35 DJI_SDKCC，经 IIC_SCL/SDA/NRST 到 PB6/PB7/PB5 | [[wiki/sources/stm32-hal-i2c|I2C 实现]] 对应，绑定及芯片实际状态未知 |
| 高功率请求 | U4 PD1 无外接网络线 | [[wiki/sources/stm32-high-power-pin|高功率 GPIO]] 使用 PD1；完整硬件链路未证实 |
| 交互 | 图示 PWM1/2/3 接口 | [[wiki/sources/stm32-widget-sample|Widget 回调]] 仅保存值和日志，不能推定已驱动这些接口 |

原理图全图及 CN2/U4 放大图已视觉检查；Poppler 报告部分字体缺失，中文或未读细节不据此推断。页码、图签、视觉范围见 [[wiki/sources/stm32-board-schematic|原理图来源笔记]]。供电器件、连接器名称均只表示图示设计，不证明额定能力或实物安全。

## 启动与功能边界

[[wiki/sources/stm32-main|main]] 启动 FreeRTOS；[[wiki/sources/stm32-application|应用任务]] 注册平台回调、初始化核心、读取飞机信息，按编译开关启动服务，最后启动应用。[[wiki/sources/stm32-config|配置]] 当前仅启用 Widget 示例开关，电源管理开关被注释。

[[wiki/sources/stm32-power-sample|电源示例]] 的 SkyPort V3 / E-Port V2 排线分支选 17 V。存在 API 调用源码并不代表该服务当前启用，更不代表申请或输出成功。不要把旧板 24 V 目标写成新板默认行为。

## 工程依赖与版本

[[wiki/sources/stm32-keil-project|Keil 工程]] 目标 STM32F407VGTx，SDK 头文件及静态库仍指向 `xianyumaijia/Payload-SDK-release-v3.14.0/psdk_lib`；导出的固件目录尚非独立依赖集合。根仓库 SDK 版本与该工程使用版本须区分。此前修正版本混用后的零错误、零警告 Rebuild 属于 [[wiki/experiments/keil-long-path-2026-11-02|既有编译记录]]，本次没有重编译。

[[wiki/sources/stm32-link-layout|链接脚本]] 的应用地址是 0x08010000，仍需核对 bootloader、向量表与烧录布局；不得把编译通过当作直接烧录可用。

## 冲突与不确定性

- 图纸 PD1 无外接网络与代码高功率回调之间存在适配证据缺口，尚未提出源码或硬件修复。
- GPIO 初始化注释、时钟注释与实现存在差异；来源页按实际代码分别记录。
- UART GetStatus 无条件报告连接，不能用于证明飞机连接成功。
- 未核对 PCB、物料实装、连接器物理方向、实际飞机固件版本、认证绑定及输出能力；已收到用户的 M400 / VCC 13.7 V 测量报告，但不是完整电源验证。
- 当前完成原理图和 13 个关键源码/配置文件的限定摄取；bootloader、其余功能模块、资源文件、第三方 HAL/RTOS/USB 栈及二进制仍待摄取，不宣称全目录审计完成。

## 相关页面

- [[wiki/sources/source-inventory|逐文件哈希与范围]]
- [[wiki/project-overview|项目概览]]
- [[wiki/index|Wiki 索引]]
