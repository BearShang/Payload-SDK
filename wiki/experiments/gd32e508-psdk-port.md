---
title: GD32E508RET6 载荷通信与 24 V 申请的离线移植核查
type: experiment
status: draft
updated: 2026-12-09
sources:
  - datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Firmware/GD32E50x_standard_peripheral/Include/gd32e50x_gpio.h
  - datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Firmware/CMSIS/GD/GD32E50x/Include/gd32e50x.h
  - datasheets/MCU/GD32E508RET6/GD32E508xx_Datasheet_Rev1.8.pdf
  - datasheets/MCU/GD32E508RET6/GD32E50x_用户手册_Rev2.1.pdf
  - hardware/DJI-PSDK_v1.0/sch/Schematic1/PWR.esch2
  - hardware/DJI-PSDK_v1.0/sch/Schematic1/MCU.esch2
  - datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Examples/USBHS/usb_device/cdc_acm/src/system_gd32e50x.c
  - datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Examples/USBHS/usb_device/cdc_acm/src/gd32e50x_hw.c
  - hardware/Netlist_Schematic1_2026-12-02.tel
  - samples/archieve/sample_c/platform/rtos_freertos/gd32f527_development_board/hal/hal_uart.c
  - samples/archieve/sample_c/platform/rtos_freertos/gd32f527_development_board/drivers/GD32F5xx_usb_library/device/class/cdc/Source/cdc_acm_core.c
  - test/raw/stm32-m400-24v-request-2026-12-08-132839.json
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/pc_power_request.c
  - samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/FreeRTOSConfig.h
tags:
  - gd32e508
  - payload-sdk
  - power-management
---

# GD32E508RET6 载荷通信与 24 V 申请的离线移植核查

## 已有台架基线

STM32 的[单次申请记录](../../test/raw/stm32-m400-24v-request-2026-12-08-132839.json)显示，M400、SkyPort V3、E1 与预期匹配，24 V 请求返回 0。该记录未填写 VCC 万用表读数。原板的[手动触发代码](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/pc_power_request.c)在应用启动后复查挂载信息，随后调用 `DjiPowerManagement_ApplyHighPowerSyncV2(E_DJI_HIGH_POWER_VOLTAGE_24V)`。原板请求线由 R64 拉低，移植时需核对实际载荷接口电路。

## DJI-PSDK_v1.0 原理图评审

2026-12-09，嘉立创 EDA Pro 4.1.126 通过 MCP 读回 `Schematic1`（`6e18c3d08d17985a`）的 V1.0 网表。严格原理图 DRC 返回 0 条违规。目标板已采用原生 USB，CN1 的 D+、D− 经 U38 到 U1 的 PA12、PA11。24 V 实机验收仍需记录请求返回码及 XT30 上 VCC 对 GND 的稳定读数。[PWR 原理图](../../hardware/DJI-PSDK_v1.0/sch/Schematic1/PWR.esch2) · [MCU 原理图](../../hardware/DJI-PSDK_v1.0/sch/Schematic1/MCU.esch2)

- 用户确认 `13V7`、`17V`、`24V` 三灯表示软件已发出的请求档位。三灯分别由 PB5、PB4、PB3 低电平点亮。
- 用户确认按现图保留 U3 输出电容 C12（100 µF／6.3 V 钽电容）。3.3 V 纹波及负载瞬态响应留待样板测量。

### V1.0 整图审查结论

2026-12-09 复核同一工程的 PWR（11:51:26）和 MCU（12:52:15）。分别激活两页，MCP 读回的整图网表完全一致，含 39 个器件、28 个网络。两次严格原理图 DRC 均返回空违规列表。按已确认的 Q1–Q4 和 M400／SkyPort V3／E1 的 USB 2.0 通信、24 V 请求目标，本次原理图审查完成，未发现新的改图项。

| 审查项 | 网表与资料核对结果 |
| --- | --- |
| CN1 接口 | 已对照 DJI 表逐项检查 1–45 脚。16 个电源脚并入 VCC，16 个参考地脚接 GND。43 脚 ONLINE 接地，36 脚经 R1（0 Ω）接地，35 脚接 PPS 测试点。保留脚、未使用的 SuperSpeed 对和本设计未使用的 37 脚均未进入连接网络。[DJI E-Port V2 同轴引脚定义](https://developer.dji.com/doc/payload-sdk-tutorial/en/payload-quick-start/configure-the-hardware-environment/drone-port.html) |
| USB 与供电 | CN1-12 经 U38 的 4–3 绕组到 U1-45（PA12／DP），CN1-13 经 1–2 绕组到 U1-44（PA11／DM）。U2-1 为飞机 VCC 直出，U2-2 为 GND。U3 由 VCC 供电，R9／R10 将降压输出设为标称 3.30 V。L1 后接齐 U1 的 VDD、VDDA、VBAT，VSS、VSSA 接地。[PWR 图页](../../hardware/DJI-PSDK_v1.0/sch/Schematic1/PWR.esch2) · [MCU 图页](../../hardware/DJI-PSDK_v1.0/sch/Schematic1/MCU.esch2) |
| 启动、调试与指示 | BOOT0 经 R188 下拉，NRST 有 R2 上拉及 C8 对地。SW-1、SW-2、SW-3 分别为 SWDIO、SWCLK、GND。PB3（24V 灯）、PB4（17V 灯）复位默认是 JTDO、NJTRST。固件应释放 JTAG 引脚、保留 SWD，再配置请求灯为低有效 GPIO，库内对应 `GPIO_SWJ_SWDPENABLE_REMAP`。PB5 对应 13V7 灯。[GD32E508 引脚表](../../datasheets/MCU/GD32E508RET6/GD32E508xx_Datasheet_Rev1.8.pdf#page=40) · [固件库重映射定义](../../datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Firmware/GD32E50x_standard_peripheral/Include/gd32e50x_gpio.h) |

板级验收待实测：3.3 V 纹波及负载瞬态、X1 冷启动、USB 枚举与重连、PSDK 对 M400／SkyPort V3／E1 的识别和应用启动，以及单次 24 V 请求返回码和 XT30 实测电压。本轮未核验 PCB 封装与走线、连续带载能力或实物运行。

### USB 时钟与校准参考

**改图后（2026-12-09）。** MCP 复核 MCU 页 V1.0（更新时间 12:52:15），X1 为 25 MHz 无源晶体 X322525MOB4SI。1、3 脚分接 U1 的 5 脚 OSCIN、6 脚 OSCOUT，2、4 脚接地。C212、C213 各为 12 pF，分别从两端接地。严格原理图 DRC 返回 0 条违规。GD32E508 的 `HXTAL_VALUE` 默认 25 MHz，CDC 示例外部时钟分支按 25 MHz ÷ 5 × 96 生成 480 MHz USB PLL 时钟。实际起振、USB 枚举及 PSDK 握手待样板验证。[MCU 页](../../hardware/DJI-PSDK_v1.0/sch/Schematic1/MCU.esch2) · [目标芯片时钟定义](../../datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Firmware/CMSIS/GD/GD32E50x/Include/gd32e50x.h) · [USB 时钟分支](../../datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Examples/USBHS/usb_device/cdc_acm/src/gd32e50x_hw.c)

X1 的标称负载电容为 12 pF，两颗 12 pF 电容的串联等效为 6 pF，配合约 6 pF 有效寄生才对应标称负载。板级寄生尚未测定。数据手册表 4-13 给出 3.3 V 时 HXTAL 反馈电阻典型值 400 kΩ。2026-12-09 用户确认 Q4 按现图继续：X1 保留无外接反馈电阻的接法，忽略 AN078 的外并 1 MΩ 建议。本项评审已关闭。[晶体物料 C9006](https://www.lcsc.com/product-detail/SMD-Crystal-Resonators_Yangxing-Tech-X322525MOB4SI_C9006.html) · [E508 数据手册](../../datasheets/MCU/GD32E508RET6/GD32E508xx_Datasheet_Rev1.8.pdf#page=64) · [AN078 晶振电路说明](https://www.gd32mcu.com/data/documents/applicationNote/AN078%20GD32E5xx%20Hardware%20Development%20Guide_Rev1.4.pdf#page=17)

**改图前。** MCU 未接外部高速晶振。厂商 CDC 示例默认等待 HXTAL，也提供需另行校准的 IRC48M 分支，倍频保留参考源的相对频差。[系统启动](../../datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Examples/USBHS/usb_device/cdc_acm/src/system_gd32e50x.c) · [USB 时钟分支](../../datasheets/MCU/GD32E508RET6/GD32E50x_Firmware_Library_V1.7.0/Examples/USBHS/usb_device/cdc_acm/src/gd32e50x_hw.c)

E508 数据手册 Rev1.8 表 4-19 给出的 IRC48M 出厂校准精度，在 3.3 V、25 °C 为 ±2%，温度等级 6 在 −40 至 +85 °C 为 −4% 至 +5%。用户手册 Rev2.1 第 122 页给出 48 MHz、500 ppm 的 USB 时钟要求，第 161–166 页列出的 CTC 硬件参考源为 LXTAL 和 GPIO 的 CTC_SYNC。第 1144 页修订记录说明曾删除 CTC 章节关于 USB 和 SOF 的描述。第 203 页的 TIMER1 可接收 USB SOF，若采用软件校准，仍需独立证明其实现、冷启动和重连表现。[E508 数据手册](../../datasheets/MCU/GD32E508RET6/GD32E508xx_Datasheet_Rev1.8.pdf#page=67) · [E50x 用户手册](../../datasheets/MCU/GD32E508RET6/GD32E50x_用户手册_Rev2.1.pdf#page=161)

兆易创新 AN078 Rev1.4 第 2.5.5 节建议 USB 使用外部晶体或有源时钟，本次改图已采用外部晶体。[AN078 硬件开发指南](https://www.gd32mcu.com/data/documents/applicationNote/AN078%20GD32E5xx%20Hardware%20Development%20Guide_cn_Rev1.4.pdf#page=24)

## 目标与链接范围

GD32E508RET6 采用 Cortex-M33，片上 Flash 512 KiB、SRAM 128 KiB。依据相邻同步交换机工程保存的《GD32E508xx Datasheet》Rev1.8 表 2-1 的 RE 列和《GD32E50x 用户手册》Rev2.1 第 1.3.1 节，SRAM 基地址为 `0x20000000`。[兆易创新型号页](https://www.gigadevice.com/product/mcu/mcus-product-selector/gd32e508ret6)

使用 Arm Compiler 6.19、MicroLIB、硬浮点 ABI、GD32E50x V1.7.0 的 E508 启动文件与系统初始化文件。链接区为 Flash `0x08000000 / 0x80000`、SRAM `0x20000000 / 0x20000`。保留现有单次电源申请模块，以及 OSAL、UART、I²C 注册、PSDK 核心启动、飞机信息和电源管理入口。测试使用占位入口与日志输出，尚未接入实际 RTOS 任务、板级驱动或交换机业务。

| 本地 SDK 包与库目录 | Flash 装载字节 | 静态 RAM 字节 |
|---|---:|---:|
| 3.14.0，`xianyumaijia/Payload-SDK-release-v3.14.0/psdk_lib/lib/armcc_cortex-m4` | 237384 | 22160 |
| 3.13.1，`test/m400_power/psdk_lib/lib/armcc_cortex-m33` | 494184 | 27264 |

两组均与各自版本的头文件配套。3.14.0 的调用方需匹配库的短枚举、短 wchar 和硬浮点 ABI。表中 Flash 按 ELF 装载段计；M33 的 map 中 ROM 合计少 4 字节对齐填充。临时 map 为 `wiki/.tmp/gd32e508-port/m4-power.map` 和 `m33-power.map`。本地 M33 包已占用 482.6 KiB，剩余 29.4 KiB，无法同时保留原 STM32 的 64 KiB 引导区。3.14.0 在目标地址范围内链接成功，尚无该二进制在 E508 上运行的记录。

## 移植及验收

现有完整 STM32 工程 map 中 RW+ZI 合计 131480 字节，比 E508 片上 SRAM 多 408 字节，且 STM32 的 CCMRAM 地址不适用于 E508。[原 FreeRTOS 配置](../../samples/sample_c_stm32/platform/rtos_freertos/stm32f4_discovery/application/FreeRTOSConfig.h)预留 90000 字节堆。最小移植可保留原 CP2102、SkyPort V3 和认证通路，在 E508 上适配启动、中断、时基、串口、认证 I²C、RTOS 与内存配置。正式镜像需结合任务栈与运行时剩余堆复核容量。

E508 实机验收分三步：PSDK 正确读出 M400、SkyPort V3、E1，应用启动成功；手动触发一次 24 V 申请并记录返回码；实测 VCC 对 GND 并记录稳定电压。此次离线测试未烧录目标板。

## 用 E508 原生 USBHS 替换 CP2102

DJI 的 [M400 E-Port V2 接入说明](https://developer.dji.com/doc/payload-sdk-tutorial/en/payload-quick-start/quick-demo/raspberry-pi.html)支持在载荷上实现 USB VCOM，设备 VID/PID 为 `2CA3:F002`，PSDK 配置为 `DJI_USE_ONLY_UART`。飞机充当 USB Host，E508 充当 USB Device。兆易创新 E50x V1.7.0 的 `Examples/USBHS/usb_device/cdc_acm` 可作外设起点，配套 USBHS CDC 库默认 VID/PID 为 `28E9:018A`，需按该 PSDK 配置修改。本仓库的 [F527 HAL](../../samples/archieve/sample_c/platform/rtos_freertos/gd32f527_development_board/hal/hal_uart.c) 在 `USE_NATIVE_UART_ON_EPORT_V2=0` 分支将 PSDK UART0 收发交给 CDC，并从[设备描述符](../../samples/archieve/sample_c/platform/rtos_freertos/gd32f527_development_board/drivers/GD32F5xx_usb_library/device/class/cdc/Source/cdc_acm_core.c)读取标识。此处复用 HAL 接口逻辑，底层用 E508 的 USBHS 驱动。

《GD32E508xx Datasheet》Rev1.8 印刷页 39 的 LQFP64 引脚表列出 PA11（44）为 USBHS_DM，PA12（45）为 USBHS_DP。同步交换机工程的 2026-12-01 交换板原理图第 2 页 U2 明确将这两脚标为无连接，同日网表也未列入网络。另在现有[载荷板网表](../../hardware/Netlist_Schematic1_2026-12-02.tel)中，USB_DM/DP 经 R68/R67 接 U27。要直连，需把飞机侧的这对 USB 2.0 数据线单独接到 E508 并共地，保持 SkyPort 认证和高功率申请电路。USB 枚举、PSDK 握手和 24 V 输出均待 E508 实机验证。
