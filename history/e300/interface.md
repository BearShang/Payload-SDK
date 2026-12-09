# 旧转接板接口评估

2026 年 9 月历史记录。各段的“当前”和“下一步”均指段内记录的日期。

## 自制转接板申请高功率可行性评估

记录截至 2026-12-09。

> 2026-11-02：本页保留旧转接板/E300 路线分析。用户已切换 [STM32 板与固件](../../firmware/sample_c_stm32/baseline.md)；本页跳帽、GPIO 与 24 V 目标不适用于新板的已验证结论。


**现场进度更新（2026-09-08）：后续已通过 E300 J10 尝试核心通信，曾识别 M400 / 921600，但未完整初始化。恢复测试又发生设备重启，当前暂停 SDK 和控制台模块重载；未申请或测得 24 V。以下首轮评估中的未运行描述是历史范围，最新过程见 [实验记录](console.md#e300-运行期注销-ttys0-控制台的最小适配)。**

### 适用范围与结论

本地 SDK 头文件声明 3.16.0（build 2338）。首轮只分析源码和设计资料，并于 2026-09-08 补充核查 DJI 官方在线文档。随后经用户授权对 E300 做只读 SSH 能力探测；仍未运行示例、申请电压或进行电气测量。

**有条件可行，但“本自制转接板 + 普通电脑 USB Host 口直连，再补软件”不是已经成立的实现路径。** 图中没有处理器或协议桥；E-Port V2 负载通信要求 Device 端。需要先明确运行 PSDK 的处理器及 USB Device/桥接链路，再评估申请程序。

用户于 2026-09-08 明确报告：JUMP 7–8 与 3–4 分别接地，使用 M400 和 SkyPort V3 转接环。不是 ONLINE 与 HIGH_PWR_REQ 仅互连。目标电压已确认为 24 V，M1000/E300 独立供电。线缆型号及飞行器/转接环固件未知。原理图的 45 针定义与 E-Port V2 / SkyPort V3 同轴线定义相符，尚需核对实物线序。

#### 本次验收

用户使用万用表测量自制板图示 **VCC 与 GND**，读到 **24 V** 即算本次通过。这里只验收电压申请功能，尚未测得，不预先判通过。不要求 M1000 由飞机供电、DC/DC 设计、负载电流或带载能力验证；后续若需这些能力应另立范围。

已检查 E300：ARM64 Ubuntu 和开发包具备运行平台基础，但当前 UDC 目录为空，尚无可用 Device 链路。用户确认接在 J3 的两只 USB-A 之一；参考原理图显示它们分别接模组 USB3/USB2 通道，而不是串口桥，暂时无需区分哪一孔来判断当前阻塞。详见 [只读 SSH 与 J3 通路核对](interfaces.md#e300-作为-24-v-申请平台的只读验证)。下一步仅聚焦通信链路、SDK 初始化、24 V 申请与用户测压。

### 硬件与电源边界

最新运行期适配：用户授权后，用可卸载模块注销 ttyS0 console，保留 UART 驱动；115200 双向收发、日志隔离及卸载恢复/重载通过。模块保持加载，重启后恢复原 console，未修改固件或启动 PSDK。详见 [最小适配结果](console.md#e300-运行期注销-ttys0-控制台的最小适配)。此前 U-Boot 临时参数试验失败仍作为独立历史保留。

后续实测：J10 接电脑已枚举为 CP210x 且串口通路正常；但 U-Boot RAM 临时改为 console=tty0 后 ttyS0 仍被 ACPI/SPCR 注册，控制台释放未通过。已恢复原启动环境，没有保存到 Flash。详见 [J10 试验](console.md#e300-j10-控制台释放试验)；不能将板载桥接器识别成功写成 PSDK 已可运行。

最新操作状态：用户报告 J10 已连接并自行负责 5 V，授权释放串口。getty 已停用并屏蔽，ttyS0 的内核控制台仍在；启动文件已备份但未修改，未重启或启动 SDK。以下早期占用描述保留其观察时点，最新证据见 [授权后的串口准备](interfaces.md#e300-作为-24-v-申请平台的只读验证)。

追加核查发现：参考底板 **J10 自带 CP2102N USB Device 桥接器，连接 UART7**，可绕过当前未启用的 M1000 原生 UDC；J2 是下载口，不当作 PSDK 运行接口。J10 尚需核实 USB VBUS 的 5 V 来源，且按厂商映射 UART7 对应的 ttyS0 正被内核控制台与 getty 使用，不能只换线即运行。证据与限定见 [J2/J10 核查与驱动调查](interfaces.md#e300-作为-24-v-申请平台的只读验证)。

| 项目 | 已有证据与判断 | 尚缺证据 |
| --- | --- | --- |
| 在位与申请 | 原理图第 1 页：CN1-43 经 JUMP 7–8 到地，CN1-36 经 3–4 到地。用户确认安装这两组跳帽。 | 实物引脚方向、焊接及地连接的通断确认 |
| 电源出口 | CN1 电源聚合为 VCC，VCC/GND 是用户指定测点，目标 24 V；不是向电脑 USB 申请 USB PD。 | 实测电压；额定电流/负载/浪涌不属本次验收 |
| USB 供电 | USB2-1 标为 VBUS，与 VCC 无可见连接，图中无降压器。不能因官方把飞机电源命名 VBUS 而将两网相连。 | PCB/实物隔离、USB Device 端的供电与 VBUS 检测方案、反灌边界 |
| USB 数据 | 图中有 D+/D-、SuperSpeed 转接与被动/保护器件，无 MCU、USB-UART 或主机间协议桥。 | 实际线缆类型、电脑接口角色、可用 Device 控制器 |
| 功率承受 | 本图未画 VCC 限流、保险丝、反灌保护或稳压。 | 带载承受能力未验证，不纳入此次电压功能验收 |
| 其他信号 | JUMP 1–2 是 PPS 对地，5–6 是 FTS 对地，不属于本轮申请所需跳帽。 | 不评估 FTS 安全功能或任何停桨行为 |

本表来自 自制原理图第 1 页（本地资料 `hardware/archieve/SCH_Schematic2_2026-09-08.pdf`），视觉范围和限制见 [逐文件来源笔记](#自制转接板原理图)。原理图不证明实物可承受任何给定功率。继续通电验证前应先确认 VCC 与电脑 USB VBUS 没有误接；本轮不要求用户带电改线。

官方核查补充：E-Port V2 同轴线 43/36 分别为 ONLINE/HIGH_PWR_REQ，均允许直接或经 0 欧电阻接地；在位后默认 13.6 V，高电压仍需 SDK 协议选择。飞机是 USB Host，负载是 Device。因此已报告的两组接地符合该接口规则，但不是成功申请的证明。[DJI 飞行器硬件接口，核查日 2026-09-08](https://developer.dji.com/doc/payload-sdk-tutorial/cn/payload-quick-start/configure-the-hardware-environment/drone-port.html)

### 软件申请边界

#### FTS_PWM 与 24 V 申请

M400 的 E-Port V2 同轴接口第 37 脚 `FTS_PWM` 是飞行终止系统的紧急停桨输入，信号由安全载荷发给飞行器。M400 仅 E4 支持此功能。项目使用 SkyPort V3 接 E1 申请 24 V 时无需驱动该脚，高压请求使用第 36 脚 `HIGH_PWR_REQ`。接口定义核查于 2026-12-09。[DJI 飞行器硬件接口，同轴线引脚表](https://developer.dji.com/doc/payload-sdk-tutorial/cn/payload-quick-start/drone-port.html)

#### 电源管理流程

1. 先有匹配目标设备的 OSAL/HAL、真实可通信链路和合法应用配置，再完成 SDK 初始化及飞机/适配器识别。凭据不记录在 Wiki 中。本批未完整摄取 SDK Core 启动链路。
2. 初始化电源管理。头文件要求申请前注册引脚写回调；不能因为硬件固定接地就假定回调可省略或空回调必然可用。
3. 根据真实适配器分支选择 API。当前示例对 SkyPort V3 / E-Port V2 ribbon cable 调用 V2，并固定选 17 V；用户目标已明确为 24 V，应使用 E_DJI_HIGH_POWER_VOLTAGE_24V，而本轮未修改或运行示例。
4. 检查确实进入申请分支、申请返回码及后续实测结果。服务函数成功返回不一定意味着执行了申请。
5. 按用户范围，在自制板 VCC/GND 用万用表确认 24 V 即完成本次验收；不将此记录扩写为带载或飞行验证成功。本轮没有执行申请或测压步骤。

证据：[电源 API](../../psdk_lib/include/dji_power_management.h) 的 Init / RegWriteHighPowerApplyPinCallback / ApplyHighPowerSyncV2；示例（本地资料 `samples/archieve/sample_c/module_sample/power_management/test_power_management.c`） 的 DjiTest_PowerManagementStartService。API 枚举允许表达 13.6 / 17 / 24 V，不自动保证全部转接器支持每档。

官方电源管理页说明 V2 的指定电压申请用于 SkyPort V3 / E-Port V2，并将 Manifold 3 对外输出高压列为另一功能。这里不调用 OutputHighPower 来代替向飞机申请。[DJI 电源管理，核查日 2026-09-08](https://developer.dji.com/doc/payload-sdk-tutorial/en/function-overview/basic-function/power-management.html)

### 电脑直连为什么尚不可行

普通电脑 Host 口与飞机 Host 口之间，不能用被动转接或换 USB 插头建立负载 Device。当前电脑仅知运行 Windows，未查询其 USB 控制器；不能排除特殊 Device/双角色硬件，但不能假定存在。换到 Linux、WSL 或安装 libusb 本身也不创建缺失的 Device 控制器。

本仓 Linux USB HAL（本地资料 `samples/archieve/sample_c/platform/linux/raspberry_pi/hal/hal_usb_bulk.c`） 明确分 Host/libusb 与 Device/端点文件两条路径；端点头文件（本地资料 `samples/archieve/sample_c/platform/linux/raspberry_pi/hal/hal_usb_bulk.h`） 假定 /dev/usb-ffs 文件已准备好。[根 CMake](../../CMakeLists.txt) 默认 Linux/manifold3，并非 Windows 即插即用应用。本批没有验证 Windows 移植或任何 USB 枚举。

后续可评估两条路线，尚未选型、购买或实施：

- 在具备真实 USB Device 能力的 MCU / Linux 载荷板上运行 PSDK，电脑只负责开发与日志。需另审具体控制器、描述符、供电和 SDK 平台。
- 通过飞机支持的 USB-串口 Device 转换，再由 UART 接 PSDK 运行平台。若平台仍是电脑，还需电脑侧串口接口及合适的 SDK 运行环境；单个 USB-TTL 转换器插电脑不等于已经把两个 Host 接通。

官方 E-Port V2 开发指南列有 FT232、CP2102 和特定身份的 USB VCOM 路线，但它们是待匹配的通信方案，不是本被动板已经具备的功能。VCOM 的 F002 不等于本地 Bulk 示例的 F001。[DJI E-Port V2 开发套件](https://developer.dji.com/doc/payload-sdk-tutorial/en/payload-quick-start/quick-guide/E-Port%20V2.html)

### 冲突与不确定性

- 示例注释称“仅 RTOS、Linux 不申请”，函数实际按飞机/适配器选择分支。不可把注释当作 SDK 不支持 Linux 的证据。
- GD32 BSP 示例初始化 PA7 为推挽高，再按回调置高/低；与自制板固定接地方案不是可直接替换的电路。未解析官方板上的中间电路，也未验证固定接地的回调处理方式。
- 在线接口说明与本地文件是不同证据层。在线说明未另存为正式来源文件，不为 URL 伪造 SHA-256；sources 只列实际摄取的本地文件，在线链接保留核查日期，后续可能变化。
- 官方接口功率指标不能证明自制板承载能力；此次只验收 24 V 测点电压，不追加带载试验。
- 转接环、24 V 目标、E300 独立供电和 VCC/GND 测点已由用户确认。当前剩余关键项是 E300 通信接口、固定接地的回调适配和 SDK 申请链路，不以 E300 电源输入或负载电流阻塞本次任务。

## 自制转接板原理图

2026-09-08 登记 · 来源文件（本地资料 `hardware/archieve/SCH_Schematic2_2026-09-08.pdf`） · SHA-256 `ca31c43b26ab6d7a47e15bcb41963327e32dc4fd6ead4a45f7e1b3405426e3c2`

### 来源身份与范围

原始文件（本地资料 `hardware/archieve/SCH_Schematic2_2026-09-08.pdf`）
- 证据角色：硬件设计意图；文件名日期为 2026-09-08，发布版本、PCB 版本及实物一致性未知。
- 范围：唯一一页（第 1 页）完整视觉复核，另放大检查右下角 JUMP。派生图仅保存在 `wiki/.tmp/high-power/`。
- Poppler 提示缺少 Symbol / ArialUnicode 字体；已在图像中读清本次所用引脚号、网络名和连线，不据此确认所有字形无缺失。

### 证据地图与结论

- 第 1 页 CN1：连接器标注 DF36A-45S-0.4V(51)；36 为 HIGH_PWR_REQ，43 为 ONLINE，35 为 PPS_3V3，37 为 FTS_PWM。
- 第 1 页 JUMP：1/3/5/7 分别为 PPS_3V3 / HIGH_PWR_REQ / FTS_PWM / ONLINE；2/4/6/8 共地。因此 3–4、7–8 跳帽分别将请求、在位信号接地；将 3 与 7 互连并不自动提供接地。
- 第 1 页 CN1 的电源脚聚合为 VCC，另引出 VCC / GND 端子。USB2（器件位号，不是速度名称）为 USB 3.x Type-A 形态接口，1 脚标 VBUS；图中 VBUS 与 VCC 不同名、无可见连接，也无 VCC 到 VBUS 的降压电路。不能把 DJI 文档所称电源 VBUS 和此图 USB VBUS 当作同一网络。
- 第 1 页 USB 2.0 D+/D- 经 U38 共模器件转接；SuperSpeed 路径含 U41 ESD 器件、C1/C2 100 nF 及收发网络映射。本轮不作 USB 3.0 信号完整性或收发映射验收。
- 全页未见 MCU、USB-UART 桥或可执行 PSDK 的处理器，也未见 VCC 路径上的限流、保险丝、反灌保护或 DC/DC。这里只能说“本图未画出”，不能排除外部电路。

### 冲突与不确定性

#### 2026-09-09 CN1 逐脚复核

用户报告 CN1 到 U38 的通断正常，未提供测量端点编号/电阻值或 PCB。再次核对原始 PDF 哈希未变，视觉复核第 1 页 CN1 全部 1–45 号连接，并对照 [DJI 官方 E-Port V2/SkyPort V3 同轴接口定义](https://developer.dji.com/doc/payload-sdk-tutorial/cn/payload-quick-start/configure-the-hardware-environment/drone-port.html)（核查日 2026-09-09）：

| CN1 脚号 | DJI 定义 | 原理图连接 | 判断 |
| --- | --- | --- | --- |
| 1–4、11、14、21–28、44、45 | GND | GND | 一致 |
| 5、6、38 | NC | 不连接标记 | 一致 |
| 7–10、15–18、31–34、39–42 | 飞机电源 VBUS | VCC | 分组一致，仅网络命名不同 |
| 12 | USB_DP | USB_D+ | 一致 |
| 13 | USB_DM | USB_D- | 一致 |
| 19 | USB3.0_RX_N | USB_RX- | 一致 |
| 20 | USB3.0_RX_P | USB_RX+ | 一致 |
| 29 | USB3.0_TX_P | USB_TX+ | 一致 |
| 30 | USB3.0_TX_N | USB_TX- | 一致 |
| 35 | PPS | PPS_3V3 | 一致 |
| 36 | HIGH_PWR_REQ | HIGH_PWR_REQ | 一致 |
| 37 | FTS PWM | FTS_PWM | 一致 |
| 43 | ONLINE | ONLINE | 一致 |

特别复核 10/18/34/42 接各自 VCC 竖线，21–28 全部接 GND；不能因相邻网络或缩略图误读成电源/地对调。此处仅认定图纸编号到网络的映射一致，不判定 PCB 或实装无误，也未检查 SuperSpeed 全链路的收发方向。

DJI 说明官方板用白点标记 1 号脚，同轴插头在规定引脚面视图的右侧为 1 号；不可把插头接触面视图机械套用到 PCB 俯视图。[Hirose DF36 官方系列目录](https://www.hirose.com/en/product/document?clcode=CL0662-4011-4-51&documentid=en_DF36_CAT&documenttype=Catalog&lang=en&productname=DF36A-25S-0.4V%2851%29&series=DF36) 第 6 页标准型插座图已视觉复核，明确标出 Contact No.1，并列出 DF36A-45S 型号；派生图在 wiki/.tmp/high-power/hirose-df36-p6.png。渲染有字体替换警告，但编号标记、插座外形和 45S 行可读。

仍待核查 CN1 的 PCB footprint 焊盘编号与实际插座的对应，特别是 1/45 方向、12/13 所在端。图中额外编号 46–56 全接地，但它们不属于 DJI 的 45 个信号脚；需用实际封装确认是否全部为屏蔽/固定焊盘，不能仅凭原理图确认。下一步需要带焊盘号和网络名的 CN1 PCB 局部图或源文件，不建议根据尚未成立的错脚假设改线。

- PDF 不记录实物跳帽状态。2026-09-08 用户补充确认 JUMP 3–4、7–8 分别接地，飞机为 M400，使用 SkyPort V3 转接环；这属于用户报告，尚无照片或测量佐证。
- 尚无 PCB、BOM 额定值、接线照片、通断/电压测量，不能确认实物 VCC 与 USB VBUS 隔离，更不能判定可承受 24 V 或目标电流。
- PPS 和 FTS 不是本次申请跳帽，不能因其也在 JUMP 上而一并短接。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `ca31c43b26ab6d7a47e15bcb41963327e32dc4fd6ead4a45f7e1b3405426e3c2`。本轮仅建立上述范围的结论，未修改来源。
- 2026-09-09：查询回查 CN1 1–45 脚；原始文件 SHA-256 不变，逐脚网络与 DJI 在线定义一致，新增封装/实装编号方向的未验证边界。未重新摄取文件或改变 ingested_at。
