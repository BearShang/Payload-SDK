# STM32 源码与原理图依据

以下来源按 2026-11-02 的版本登记。哈希对应当时审阅的文件；路径指向迁移后的位置。11 月的开关与运行状态应与 12 月的[运行基线](baseline.md)分开查阅。

## STM32 应用初始化

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/application/application.c) · SHA-256 `6e872cc0cb07a716fdd494982ef0caba22890cfa769cac6c6c1992cee76e82b4`

迁移复核（2026-12-09）：当前文件 SHA-256 `6a89b2c8d4355fbb66bcf41176864b2b7e4b3d8aa3ef0960d385d349011f98c5`。当前应用包含 12 月的请求状态处理，本轮调整了配置路径提示。

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/application/application.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

DjiUser_StartTask 注册 OSAL、UART、I2C、日志，填入应用信息后调用 DjiCore_Init、GetBaseInfo，按配置启动模块，最后 DjiCore_ApplicationStart。高功率回调注册与 StartService 受 CONFIG_MODULE_SAMPLE_POWER_MANAGEMENT_ON 控制；Widget 受对应宏控制。凭据字段不摘录。读取启动与模块分支，非运行结果。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `6e872cc0cb07a716fdd494982ef0caba22890cfa769cac6c6c1992cee76e82b4`。

## STM32 板原理图

2026-11-02 登记 · 来源文件（本地资料 `hardware/archieve/SCH_PSDK_STM32_2026-11-02.pdf`） · SHA-256 `0b4287ce813ca35261b45cd93af6a159c354ad8c3e55f3afcce29c7781bf126d`

### 来源身份与范围

原始文件（本地资料 `hardware/archieve/SCH_PSDK_STM32_2026-11-02.pdf`）。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

第 1 页全图及 CN2、U4 放大视觉复核。图签 PSDK_STM32 / Board1 / V1.0，图内日期 2026-10-10；文件导出日期不代表硬件修订日期。U4 标注 STM32F407VGT6，X2 为 8 MHz。CN2 标注 E-Port V2 (M400)，12 经 22 Ω 到 USB_DP、13 经 22 Ω 到 USB_DM；U27 为 CP2102-GM。U4 PB10 接 USART3_RX 网络、PB11 接 USART3_TX 网络，网络名需结合 U27 的 RXD/TXD 理解，不能仅看 TX/RX 字样判断 MCU 方向。U4 PA2/PA3 到 USART2_TX/RX，U33 为日志接口；U35 标注 DJI_SDKCC，IIC_SCL/SDA/NRST 到 PB6/PB7/PB5。U4 PD1（82 脚）未画出外接网络，不能证明高功率回调接到飞机。图上 U31/U32 标注 TPS5430DDAR、5 V 输出，U16 标注 TEB/70433DBVR、3.3 V 输出；仅记录图示意图，不评估额定功率。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `0b4287ce813ca35261b45cd93af6a159c354ad8c3e55f3afcce29c7781bf126d`。

## STM32 模块开关

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/application/dji_sdk_config.h) · SHA-256 `13a31b9f1fc29c9064551fa7445b54b327e3f956bb642761e89d949dc1cff9e7`

迁移复核（2026-12-09）：当前文件 SHA-256 `ae419b965b2eb37e5e4992041160032cf52bf102da2dae1682bcbfa657783654`。11 月登记之后文件内容已变；迁移时读取的已启用模块宏仍为 CONFIG_MODULE_SAMPLE_WIDGET_ON。

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/application/dji_sdk_config.h)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

当前启用 CONFIG_MODULE_SAMPLE_WIDGET_ON；POWER_MANAGEMENT、UPGRADE 等示例开关被注释。应用固件版本宏为 1.33.88.99，是应用声明，不是 SDK 版本或已刷写版本。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `13a31b9f1fc29c9064551fa7445b54b327e3f956bb642761e89d949dc1cff9e7`。

## STM32 认证 I2C 适配

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/hal/hal_i2c.c) · SHA-256 `9833a65d08839a1b41c9af28b2ad105e214fde9a8f6fae5f3021f4737dd76329`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/hal/hal_i2c.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

HalI2c_Init 使用 I2C1，PB6=SCL、PB7=SDA，PB5=复位；复位拉低 50 ms、拉高等待 100 ms。收发使用传入地址左移一位，超时 50 ms。图中 U35 网络与这些宏对应，不能证明认证芯片已装配或绑定。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `9833a65d08839a1b41c9af28b2ad105e214fde9a8f6fae5f3021f4737dd76329`。

## STM32 UART 适配

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/hal/hal_uart.c) · SHA-256 `5a3a82ffeb488fc9c51b941cb5280c5435fa5cb068d3409c7c0a3fdc968851e5`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/hal/hal_uart.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

COMMUNICATION_UART_NUM=UART_NUM_3；HalUart_Init 的 SDK UART0 使用该物理串口，UART1 读写分支走 USBH_CDC。HalUart_GetDeviceInfo 返回 CP2102 VID/PID 10c4:ea60；GetStatus 对两个编号直接报告 true，不能当作实测连接。UART0 写分支没有设置 realLen；此处只记录实现，不修改。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `5a3a82ffeb488fc9c51b941cb5280c5435fa5cb068d3409c7c0a3fdc968851e5`。

## STM32 高功率引脚实现

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/apply_high_power.c) · SHA-256 `4605c707580aeb0c8f80d8fc42575eca0e3fd09d58f5bdb8f15105bb3aa5069d`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/apply_high_power.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

DjiTest_HighPowerApplyPinInit 配置 PD1、推挽输出、下拉；注释称 input floating 与实现不符。DjiTest_WriteHighPowerApplyPin 将 RESET/SET 映射为 GPIO 电平。未给 GPIO_InitStructure.Speed 赋值；未在本次修复。原理图 PD1 无外接网络，缺少完整请求链路证据。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `4605c707580aeb0c8f80d8fc42575eca0e3fd09d58f5bdb8f15105bb3aa5069d`。

## STM32 Keil 工程依赖

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx) · SHA-256 `6d0aa179355495e590b3a40bdd5d5287b7c518020d562f899bebbf0e0b63636d`

迁移复核（2026-12-09）：当前文件 SHA-256 `4ead6d4eef0b3765f70129124e0e3c4d00d0bb88dbd8b8c0f51d36352261bae8`。迁移保留 3.14 库引用，并补入离线默认配置头的搜索路径。

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.uvprojx)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

目标 STM32F407VGTx，定义 USE_HAL_DRIVER、STM32F407xx、SYSTEM_ARCH_RTOS=1。另外 MiscControls 第 340 行指定 HSE_VALUE=8000000、USE_BOOTLOADER=1、USE_USB_HOST_UART=1；这些宏不在 Define 字段中。SDK include 和静态库路径指向 xianyumaijia/Payload-SDK-release-v3.14.0/psdk_lib，不能因固件已导出而删除该依赖。此处记录此前修复后的文件状态，未重新编译；历史构建记录见编译验证页。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `6d0aa179355495e590b3a40bdd5d5287b7c518020d562f899bebbf0e0b63636d`。

## STM32 应用链接布局

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.sct) · SHA-256 `7cff0044db031f8bbed17c22704cbe477e2dfe3726ccf7e1903d071111554237`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/project/mdk/mdk_app.sct)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

LR_IROM1/ER_IROM1 起点 0x08010000、长度 0x00070000；RW_IRAM1 为 0x20000000/0x00020000。CCMRAM 区域写为 0x10000000/0x00400000，仅记录脚本字面值，不认定它是芯片实际容量。启动加载、bootloader 和向量表配套尚待核查，不能据此直接生成烧录步骤。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `7cff0044db031f8bbed17c22704cbe477e2dfe3726ccf7e1903d071111554237`。

## STM32 启动入口

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/application/main.c) · SHA-256 `bf079aeb9d32ee33fbb5aa8494317c5c7245f6a31fe9accfb43ce540193c9701`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/application/main.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

main：HAL_Init、SystemClock_Config、创建 StartTask/MonitorTask 后启动 FreeRTOS。SystemClock_Config 实际 PLLM=4、PLLN=168、PLLP=2；结合图纸 8 MHz 得到设计目标 168 MHz。注释的 PLL_N=336 与代码不同，以实现为准；两处时钟错误处理调用被注释，未验证启动行为。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `bf079aeb9d32ee33fbb5aa8494317c5c7245f6a31fe9accfb43ce540193c9701`。

## STM32 电源管理示例

2026-11-02 登记 · [来源文件](module_sample/power_management/test_power_management.c) · SHA-256 `e90cb2e24335c8702ef560849b9a6df044d7a139bb84f3e7549481a6ad4dac4d`

### 来源身份与范围

[原始文件](module_sample/power_management/test_power_management.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

DjiTest_PowerManagementStartService 初始化电源模块并读取飞机信息；SkyPort V2/X-Port/SkyPort V3/E-Port V2 排线或 FC30 条件进入高功率分支。SkyPort V3 和 E-Port V2 排线分支选择 E_DJI_HIGH_POWER_VOLTAGE_17V，调用 ApplyHighPowerSyncV2；其他条件分支用 ApplyHighPowerSync。当前配置并未启用该服务。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `e90cb2e24335c8702ef560849b9a6df044d7a139bb84f3e7549481a6ad4dac4d`。

## STM32 日志串口配置

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.h) · SHA-256 `0ccbb62ff68d8e53c6f861c28e0d243b758de1491c4aacc6851a8e015dc123e6`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.h)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

启用 USING_UART_PORT_1/2/3，DJI_CONSOLE_UART_NUM=UART_NUM_2，DJI_CONSOLE_UART_BAUD=921600；这是日志口设置，不能据此断言飞机通信口固定为同一速率。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `0ccbb62ff68d8e53c6f861c28e0d243b758de1491c4aacc6851a8e015dc123e6`。

## STM32 串口驱动

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.c) · SHA-256 `69668a8646ecac915c44fe07c6a68b0e6d2c25f575a501125c6db759d955f533`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/uart.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

UART_Init 根据 UART_NUM_1/2/3 选择 USART1/2/3，波特率由调用参数提供；UART_Read/Write 使用环形缓存，USARTx_IRQHandler 处理收发。本次聚焦初始化、读写和中断结构，未完成并发、溢出及错误路径审计。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `69668a8646ecac915c44fe07c6a68b0e6d2c25f575a501125c6db759d955f533`。

## STM32 串口引脚

2026-11-02 登记 · [来源文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/stm32f4xx_hal_msp.c) · SHA-256 `00f330f0d11a260709a966a553a561bd7bb03b3252f7d9c905e2f4285bcf8493`

### 来源身份与范围

[原始文件](platform/rtos_freertos/stm32f4_discovery/drivers/BSP/stm32f4xx_hal_msp.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

USART2_TX/RX 宏为 PA2/PA3；USART3_TX/RX 宏为 PB10/PB11，AF7。HAL_UART_MspInit 配置时钟、GPIO 与中断。结合图纸 PB10 网络名 USART3_RX 指向桥接器接收端，不应把网络名当 MCU 引脚功能。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `00f330f0d11a260709a966a553a561bd7bb03b3252f7d9c905e2f4285bcf8493`。

## STM32 Widget 示例

2026-11-02 登记 · [来源文件](module_sample/widget/test_widget.c) · SHA-256 `9d174a1df9a374d22ff558c08880abe4b6b431e071711f791c82496206886057`

### 来源身份与范围

[原始文件](module_sample/widget/test_widget.c)。用户于 2026-11-02 指定当前板卡及固件，说明均从 xianyumaijia 导出；这是用户提供的来源关系，不等于上游真实性或逐字节一致性证明。

### 证据地图与结论

DjiTest_WidgetStartService 注册资源与回调。DjiTest_WidgetTask 每 200 ms 更新浮窗时间与日志；SetWidgetValue 记录日志并保存 s_widgetValueList，GetWidgetValue 读回。此回调没有 PWM 驱动操作；图纸 H2/H3/H4 有 PWM 标号不等于该 UI 已实现舵机控制。

### 冲突与不确定性

限定于上述图纸或源码范围，未烧录、运行、访问设备或测量。第三方驱动、库二进制及其他模块不据此视为已摄取。

### 修订历史

- 2026-11-02：首次登记；旧哈希无，新 SHA-256 `9d174a1df9a374d22ff558c08880abe4b6b431e071711f791c82496206886057`。
