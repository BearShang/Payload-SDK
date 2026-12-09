# SDK 版本与接口依据

根包头文件声明 3.16.0（build 2338）。STM32 应用工程固定使用配套的 3.14 头文件与静态库。以下条目给出声明、示例实现和版本边界。

## GD32 高功率 GPIO 示例

2026-09-08 登记 · 来源文件（本地资料 `samples/archieve/sample_c/platform/rtos_freertos/gd32f527_development_board/drivers/BSP/apply_high_power.c`） · SHA-256 `4976d4b10c2843259e076379f790e81400ac9e674cf4bae704de81ea413d7768`

### 来源身份与范围

原始文件（本地资料 `samples/archieve/sample_c/platform/rtos_freertos/gd32f527_development_board/drivers/BSP/apply_high_power.c`）
- 全文件阅读；适用 GD32F527 示例的 BSP，不是自制板驱动。文件注释的 V2.0.0 / 2019-09-20 不用作本仓 SDK 版本。

### 证据地图与结论

- `HIGH_POWER_APPLY_PORT/PIN` 为 GPIOA / GPIO_PIN_7。
- `DjiTest_HighPowerApplyPinInit` 将 PA7 配为无上下拉、推挽输出，并通过 GPIO_BOP 置高。
- `DjiTest_WriteHighPowerApplyPin` 对 RESET 写 GPIO_BC（低），对 SET 写 GPIO_BOP（高），未知枚举返回错误。

### 冲突与不确定性

- 不能推定 PA7 到官方板 HIGH_PWR_REQ 之间没有反相/缓冲器件，本批未摄取官方 GD32 开发板原理图。
- 自制板图中没有 GD32；若以后使用 GPIO，与硬接地节点的电气连接必须单独设计，不能直接照搬推挽置高。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `4976d4b10c2843259e076379f790e81400ac9e674cf4bae704de81ea413d7768`。本轮仅建立上述范围的结论，未修改来源。

## Linux USB Bulk 端点配置

2026-09-08 登记 · 来源文件（本地资料 `samples/archieve/sample_c/platform/linux/raspberry_pi/hal/hal_usb_bulk.h`） · SHA-256 `22e7e24e04da2b307d16c615a83a361edb9493f773304eab14b53daf220a1be4`

### 来源身份与范围

原始文件（本地资料 `samples/archieve/sample_c/platform/linux/raspberry_pi/hal/hal_usb_bulk.h`）
- 全文件阅读；仅为 Raspberry Pi 示例头文件的配置快照。

### 证据地图与结论

- `LINUX_USB_BULK1/2/3_EP_IN_FD` 与 OUT_FD 指向 /dev/usb-ffs/bulk1、bulk2、bulk3 的 ep1 / ep2。
- `LINUX_USB_VID/PID` 为 0x2CA3 / 0xF001；三组接口号为 0、1、2，端点为对应的 IN/OUT 地址。
- 包含 POSIX/Linux 风格头文件。这不是 Windows USB 驱动或可自动创建的 COM 口。

### 冲突与不确定性

- 本配置的 F001 为此 Bulk 示例身份，不应与官方网页的 USB VCOM F002 混同。
- 端点文件路径只是预期配置，不证明本机存在这些端点或已完成枚举。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `22e7e24e04da2b307d16c615a83a361edb9493f773304eab14b53daf220a1be4`。本轮仅建立上述范围的结论，未修改来源。

## Linux USB Bulk 适配实现

2026-09-08 登记 · 来源文件（本地资料 `samples/archieve/sample_c/platform/linux/raspberry_pi/hal/hal_usb_bulk.c`） · SHA-256 `56b805bf27b10d3044455c63a02ac218883c63a42e3ae2524210d9211dec17fe`

### 来源身份与范围

原始文件（本地资料 `samples/archieve/sample_c/platform/linux/raspberry_pi/hal/hal_usb_bulk.c`）
- 全文件阅读；摄取范围限 USB Host / Device 路径与依赖，不是全面代码质量审计或所有 Linux 平台结论。

### 证据地图与结论

- `HalUsbBulk_Init` 依据 `usbBulkInfo.isUsbHost` 分支。
- Host 路径在 LIBUSB_INSTALLED 条件内调用 libusb 打开设备并声明接口。
- Device 路径打开头文件指定的端点文件；读写路径对文件描述符调用 read / write。
- `HalUsbBulk_GetDeviceInfo` 填写 VID/PID 和三个 Bulk 接口的元数据；此函数不创建 USB 控制器或 gadget。
- 因而“已有 libusb 代码”不能证明主机口能充当 USB Device；两个分支对硬件及系统配置有不同前提。

### 冲突与不确定性

- gadget 描述符初始化、UDC、目标主板 USB Device 能力及 Windows 移植均未验证。
- 本轮没有打开任何 USB 文件、枚举设备或调用以上函数。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `56b805bf27b10d3044455c63a02ac218883c63a42e3ae2524210d9211dec17fe`。本轮仅建立上述范围的结论，未修改来源。

## 电源管理 API 声明

2026-09-08 登记 · [来源文件](../psdk_lib/include/dji_power_management.h) · SHA-256 `51cfcbcab2f3fd54e377a3b7b0fb09bfe805a8ed68abb33543ccfd65e4649b63`

### 来源身份与范围

[原始文件](../psdk_lib/include/dji_power_management.h)
- 证据角色：本仓 SDK 公共头文件声明。全文件阅读；高功率 API 为主要摄取范围。
- 对应本仓版本见 [版本声明](#本仓-sdk-版本声明)；不是已链接二进制的运行查询。

### 证据地图与结论

- `DjiPowerManagement_Init`：使用电源管理前初始化。
- `DjiPowerManagement_RegWriteHighPowerApplyPinCallback`：头文件要求在申请前注册引脚写回调；枚举 RESET 为低、SET 为高。
- `DjiPowerManagement_ApplyHighPowerSync` 与 `DjiPowerManagement_ApplyHighPowerSyncV2`：向飞机同步申请高功率；注释给出的最长执行时间略大于 600 ms。
- V2 使用 `E_DjiHighPowerVoltage`，枚举电压 13.6 / 17 / 24 V。声明本身不证明所有飞机、转接器或固件都支持每一档。
- `DjiPowerManagement_OutputHighPower` 专用于 Manifold 3 对外高压输出，不是本自制转接板向飞机请求电源的替代 API。
- 关机回调不得阻塞；头文件说明准备等待时间为 10 s。

### 冲突与不确定性

- 无 SDK 私有实现，未确认固定接地时 SDK 回调的实际调用顺序、重试行为或是否可以省略回调。
- API 成功返回不等于负载端实测电压正确，也不等于获得额外于平台规格的功率。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `51cfcbcab2f3fd54e377a3b7b0fb09bfe805a8ed68abb33543ccfd65e4649b63`。本轮仅建立上述范围的结论，未修改来源。

## 高功率申请示例分支

2026-09-08 登记 · 来源文件（本地资料 `samples/archieve/sample_c/module_sample/power_management/test_power_management.c`） · SHA-256 `e2a3ca208d122d4996abc948887b63bf8fc646a5a985ea6e00b88185a52c754f`

### 来源身份与范围

原始文件（本地资料 `samples/archieve/sample_c/module_sample/power_management/test_power_management.c`）
- 全文件阅读，证据角色为本仓特定示例实现；版本边界见 [SDK 版本声明](#本仓-sdk-版本声明)。

### 证据地图与结论

- `DjiTest_RegApplyHighPowerHandler` 要求 pinInit 和 pinWrite 均非空，再保存处理器。
- `DjiTest_PowerManagementStartService` 先初始化电源管理、获取飞机基础信息。
- SkyPort V2、X-Port、SkyPort V3、E-Port V2 ribbon cable，或 aircraftType 为 FC30 时进入申请分支；分支要求引脚处理器，执行 pinInit 并注册 pinWrite。
- SkyPort V3 / E-Port V2 ribbon cable 分支选择 V2，示例固定请求 17 V；其他上述分支使用旧 API。退出申请分支后还会注册关机通知。
- 不能仅凭这个服务函数成功返回认定已申请：不匹配申请分支时也可能走到最后返回成功。

### 冲突与不确定性

- 注释声称仅 RTOS 申请、Linux 不申请，但该函数实际以飞机/适配器分支判断，没有相应 OS 条件编译。应区分过时注释、函数实现以及尚未完整摄取的上层调用链。
- 未运行，未验证平台覆盖；示例默认 17 V 不代表本项目已经选定 17 V。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `e2a3ca208d122d4996abc948887b63bf8fc646a5a985ea6e00b88185a52c754f`。本轮仅建立上述范围的结论，未修改来源。

## 根构建入口的平台范围

2026-09-08 登记 · [来源文件](../CMakeLists.txt) · SHA-256 `18b663d7bf19f4d9b446dbebc3de84894d6cf30199e7d2e86685473a57f91a59`

### 来源身份与范围

[原始文件](../CMakeLists.txt)
- 全文件阅读；仅解释现有入口，不配置或运行构建。

### 证据地图与结论

- `USE_SYSTEM_ARCH` 默认 LINUX，也有 RTOS 分支。
- Linux 分支加入 C/C++ manifold3 示例，并通过 uname -m 区分 x86_64 / aarch64 的 GNU/Linux SDK 静态库路径。
- RTOS 分支配置 arm-none-eabi 工具链并加入 STM32F4 示例目录。
- 此入口没有 Windows 原生构建分支；默认入口也不是自动选择 Raspberry Pi 或自制板。

### 冲突与不确定性

- 未全仓清点可用二进制，不据此断言任何 Windows 移植绝无可能。
- 更换运行环境并不能单独解决 USB Host / Device 的硬件角色。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `18b663d7bf19f4d9b446dbebc3de84894d6cf30199e7d2e86685473a57f91a59`。本轮仅建立上述范围的结论，未修改来源。

## 本仓 SDK 版本声明

2026-09-08 登记 · [来源文件](../psdk_lib/include/dji_version.h) · SHA-256 `c69d052d7b71f625192e9fd9b1436005f9db3d36dbb789d6166b96999cf8d66a`

### 来源身份与范围

[原始文件](../psdk_lib/include/dji_version.h)
- 全文件阅读；证据角色仅为编译期版本宏。

### 证据地图与结论

- `DJI_VERSION_MAJOR/MINOR/MODIFY` 为 3 / 16 / 0。
- `DJI_VERSION_BETA` 为 0，`DJI_VERSION_BUILD` 为 2338。
- 本轮技术分析以“头文件声明 3.16.0，build 2338”的本地快照为准。

### 冲突与不确定性

- 未读取二进制版本、未启动 SDK；不能保证所有库文件或目标固件与宏一致。

### 修订历史

- 2026-09-08：首次摄取；旧哈希无，新哈希 `c69d052d7b71f625192e9fd9b1436005f9db3d36dbb789d6166b96999cf8d66a`。本轮仅建立上述范围的结论，未修改来源。
