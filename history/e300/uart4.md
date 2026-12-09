# E300 UART4 板级配置记录

2026 年 9 月历史记录。各段的“当前”和“下一步”均指段内记录的日期。

## E300 UART4 的 ACPI 禁用状态与信号电平

2026-09-08 登记 · [来源文件](../../test/raw/e300-uart4-acpi-audit-2026-09-08.json) · SHA-256 `4989d43b1c630de08f26b0ec2a12708357a277b1c983f1b3e8d4003fa1cb2694`

[新增选择性记录](../../test/raw/e300-uart4-acpi-audit-2026-09-08.json)。首次登记无旧哈希，新哈希见 frontmatter，不覆盖前次检查。下载发行版 acpica-tools 并仅解包至设备侧独立审查目录，未系统安装；iasl 只读反编译当前 DSDT，没有加载修改表。

### 已定位的软件阻塞

当前 56043 字节 DSDT 的 SHA-256 为 ff78c38fdaa33ad52e88f5e5283e789db42dc7b3a1605b8c4ac35aa1b3d785c2。其中 UART4 对应命名空间 COM1，而非按名字猜测的 UART4：HID MCOM0001、serial_id=4、MMIO 0x0071B000、长度 0x1000、中断 0x38。其 _STA 方法固定 Return (Zero)，sysfs MCOM0001:00 的路径为 COM1，状态也为 0。另一实例 :01 才是 COM0，说明 sysfs 枚举后缀不能代替硬件编号。

此前名称筛选只查 UART/URT/SER 因而未匹配，并非 ACPI 缺少 UART4 描述。此次证据明确为已描述但禁用。UART7 的 COM7 仍返回 0x0F，用作控制台。

运行内核 /proc/config.gz 确认 SERIAL_MTHREADS=y、ACPI_TABLE_UPGRADE=y，CUSTOM_METHOD 和 CONFIGFS 均未启用。没有现成的 ACPI configfs 热加载接口。pinctrl 调试文件只有表头，尚无法据此确定引脚复用。UART4 描述的 clock-frequency 为 4000000，只是固件属性，不是实测时钟；不能保证仅把状态改为可用便能正确通信。

[厂商 ACPI 文档](https://docs.mthreads.com/e300/version-1.5.0/e300-doc-online/boot_system_config/acpi/)（2026-09-08 核查）解释 _STA=0 表示设备不存在；[Linux initrd 表升级说明](https://docs.kernel.org/6.5/admin-guide/acpi/initrd_table_override.html) 提供不刷底层固件的候选覆盖机制。当前仅记录候选，不修改 initrd、启动配置或重启；仍需确认实际启动路径、完整资源和回滚方式。

### UART4 不同于 J10 的电平

跨库 模组规格书（本地资料 `../../MTT_E300/datasheet/E300/E300模组对应底板资料260306/模组开发资料_2026-03-06/02_SOM模组规格书与设计指南/M1000 MXM模组规格书_2026-03-05.pdf`） 第 13 页完整视觉复核：UART4 RXD/TXD 为 CMOS 1.8 V，分别在 E3-4/E3-6；UART7 RX/TX 是 CMOS 3.3 V。文件哈希 d97abfb981a54ac820ec69c3597ab069830054a36a592d89486b8d112bf59331，与此前一致。

跨库 参考底板原理图（本地资料 `../../MTT_E300/datasheet/E300/E300模组对应底板资料260306/模组开发资料_2026-03-06/01_SOM模组底板参考设计原理图和PCB/01_原理图/01_Design_Entry_HDL/602-10035-0000-300.pdf`） 第 33 页完整视觉复核：J26 的 1/3 脚分别引出 UART4 TX/RX，经零欧电阻及 ESD 支路，没有此路径的电平转换。哈希 fb36040c76f54cc0ac9a46034f8d1f21b035af007dc9eaef89e4b48dd4d73547，与此前一致。实物插口、装配及额外转换板仍待核对；不能由参考设计直接宣布实物可接。

已询问外置模块型号与 TX/RX 电平，并提示未确认时先断开信号线。此处是逻辑电平，独立于用户自行负责的 USB 5 V 供电。没有发送测试数据，未要求对调线，未声明电气损坏或重启由该接法导致。

## E300 UART4 临时启动的 DMA 错误与回滚

2026-09-08 登记 · [来源文件](../../test/raw/e300-uart4-boot-trial-2026-09-08.json) · SHA-256 `d9608ed81f93fb96b99eb96b5b4c3e37ad753a1a122181ab23da27bd404af70d`

[选择性现场记录](../../test/raw/e300-uart4-boot-trial-2026-09-08.json)。首次登记无旧哈希，新哈希见 frontmatter。用户明确允许一次受控试启动及失败后走原路径恢复。本轮两次正常重启均由任务明确发起，分别用于试验与回滚，不计为此前未知原因重启。

### 临时启动结果

先只读核对实际启动分区 Image 哈希未变及 EFI UTF-16 initrd 选项，再以独立文件 psdk-uart4.cpio 放入该分区；没有覆盖 Image、设备树或启动配置。COM5 保留 115200 控制台，COM6 没有打开。重启后在倒计时出现时中断至 U-Boot，回读确认原 bootcmd 为 run nvmeboota，加载原 Image，通过 RAM 中 bootargs 加入独立 initrd。未保存环境。

第一次参数写法因 U-Boot 引号/转义行为不符合预期，被回读检查发现并在启动前修正；最终单引号完整参数保留 EFI 绝对路径、原 root 和 UART7 console。不能把当前启动的 RSDP 地址硬编码用于后续启动。

- EFI 明确报告 Loaded initrd from command line option；内核报告找到表并执行 DSDT Table Upgrade。
- SSH 恢复，读取 uptime 104.98 秒；当前 DSDT 哈希精确匹配最小候选 3e0cbf96ed65b99d42b6b791bd3cf594fc5e62faa5329bc86d8e94a2a20644db。
- UART4 的 ACPI 状态从 0 变为 15，驱动开始探测，但报告 Unable to set dma mask，probe 以 -5 失败，没有任何 ttyMT 节点。
- 控制台注销模块始终未加载，UART7 console 保留。未发送 UART4 测试字节，未运行 SDK 或申请电压；没有要求对调线。

### 回滚核对

告知用户后正常重启，由未修改的原保存环境启动。SSH 恢复，uptime 132.30 秒，initrd 参数不在，UART4 状态回到 0。原 DSDT SHA-256 ff78c38fdaa33ad52e88f5e5283e789db42dc7b3a1605b8c4ac35aa1b3d785c2 和 Image SHA-256 ce510ef53d94eb077bf1765aa43e13e0c2d63304d1e7627b63e1c68243013c66 均已核对。

仅在独立测试文件哈希匹配时删除启动分区的 psdk-uart4.cpio，卸载临时挂载，关闭 COM5 助手。审查目录的离线产物保留。原有 e300-ptp4l 服务仍为 activating/start-pre，Result=success 不等于同步成功；本轮未修改该服务，未以 SSH 恢复代替全部工作负载验证。

### 下一层待核查

运行内核 ACPI_CCA_REQUIRED=y。上游 Linux v6.6 的 [acpi_dma_supported / acpi_get_dma_attr / acpi_init_coherency](https://raw.githubusercontent.com/torvalds/linux/v6.6/drivers/acpi/scan.c)（2026-09-08 回查）在要求 _CCA 且设备/祖先未提供时可以判为不支持 DMA，继而使用 dummy DMA operations。这与错误相符，是下一步候选解释；尚未获得厂商 UART 驱动完整实现或证明实际故障的唯一原因，不直接补写 _CCA=0/1 或关闭 DMA。

本记录 verified 指观察和回滚有证据，不表示 UART4 链路成立。临时覆盖机制已验证，但仅改启用状态不足以使用 UART4。

## E300 UART4 实际内核 DMA 拒绝路径

2026-09-08 登记 · [来源文件](../../test/raw/e300-uart4-dma-audit-2026-09-08.json) · SHA-256 `f2c490e359fb7a348891391832246d6e9da0845e97b5d2fe7f24c0344ac94a5e`

[选择性静态审查记录](../../test/raw/e300-uart4-dma-audit-2026-09-08.json)。首次登记，无旧哈希。范围为实际启动 Image 的反汇编和已反编译 ACPI 表，不是新一次 UART4 启动试验。

### 已确认

只读挂载启动分区，对 Image 做 SHA-256 保护，使用当前内核 kallsyms 相对 _text 的偏移定位函数，随后卸载。所读 Image 身份与此前试启动一致，不使用内容不同的根文件系统 /boot/vmlinuz 替代。

- mthreads_serial_probe 在 Image 偏移 0x737ab8 调用 dma_set_mask，参数为 64 位全一掩码；非零返回走报错和清理，字符串引用精确对应此前 Unable to set dma mask。成功分支才继续设置 coherent mask、分配 4096 字节 DMA 缓冲并注册串口。因此此处失败先于用户串口收发，换波特率或对调 TX/RX 不能解决此错误。
- 实际 Image 的 platform_dma_configure 调用 acpi_get_dma_attr / acpi_dma_configure_id；属性为零时设置 dma_dummy_ops。acpi_dma_supported 检查 flags 的 bit 11，已安装头文件该位为 cca_seen；dma_dummy_supported 恒返回零，dma_set_mask 的相应失败分支返回 -5。
- COM1 的 _DSD 只有 serial_id=4 和 clock-frequency=4000000，设备内没有 _CCA 或时钟引用。先前仅修改 _STA，不足以构成完整 UART4 平台配置。
- 所审查 probe 错误分支没有退回 PIO；不能把“关闭 DMA”当作现成的配置开关。该结论不涵盖驱动所有函数。

这些静态路径与 [Linux v6.6 ACPI 实现](https://raw.githubusercontent.com/torvalds/linux/v6.6/drivers/acpi/scan.c) 中缺少适用 _CCA 时拒绝 DMA 的规则一致（2026-09-08 回查）。与此前仅依据上游源码的候选解释相比，现已核对实际启动二进制中的关键调用路径。

### 不确定性与下一步

缺少适用 _CCA 是有力解释，但没有采集失败 probe 当时的 live dma_ops/cca_seen，不能称为动态唯一根因证明，也不能推论 UART4 硬件不支持 DMA。原始 Image 中未重定位的指针槽读数不作为运行时指针证据。

需要当前 E300 板级支持包的 UART4 完整 ACPI/设备树参考及 mthreads_serial.c，确认缓存一致性、DMA 路由、时钟、IRQ 和 pinmux。已检查的内核头文件及 MTT_E300 对应源码文件名中未找到驱动源码，不等于穷尽所有存储位置。其他设备的 _CCA=0 不是 UART4 正确取值的充分证据；不盲补 0/1，不改二进制跳过检查。

本轮没有重启、加载模块、补写 ACPI、操作串口或运行 PSDK。最终 UART4 状态仍为 0，无 ttyMT 节点，临时挂载已卸载。verified 仅指审查范围有证据，不代表 UART4 或 24 V 验证通过。

## E300 UART4 最小覆盖表的离线准备

2026-09-08 登记 · [来源文件](../../test/raw/e300-uart4-override-prepared-2026-09-08.json) · SHA-256 `0a32daa6f417fde821c3d06a8b4ee39e09e5f3111e8cfd20588b6c062c3fc4b5`

[新增选择性记录](../../test/raw/e300-uart4-override-prepared-2026-09-08.json)。首次登记无旧哈希，新哈希见 frontmatter。用户报告已使用电平转换模块并确认 TX/RX 为 1.8 V，不写成代理实测。J10 接回电脑 COM5，115200 下实际收到 E300 写出的恢复通道标记，之后 COM5 已关闭；外置桥接 COM6 枚举正常，尚未发送 UART4 测试数据。

原始 DSDT 哈希与 [上一轮审查](#e300-uart4-的-acpi-禁用状态与信号电平) 相同。初次整表重编译虽零错误，但基线 AML 在 UART4 之外也发生字节变化，拒绝加载该候选，不能仅以编译成功宣布安全。

[最小构建工具](../../tools/e300_uart4_audit/build_override.py) 仅接受已审查原始表的完整 SHA-256。对已核对的 _SB/COM1/_STA 包结构，将 Return(Zero) 改为 Return(0x0F)，更新三个包长度、表长度、OEM revision 和校验和。反向操作逐字节恢复原始表；独立 iasl 反编译与人工审核的目标源正文一致。不是通用 AML 编辑器，也没有加载内核模块。

候选 AML 为 56044 字节，SHA-256 3e0cbf96ed65b99d42b6b791bd3cf594fc5e62faa5329bc86d8e94a2a20644db；仅含该表的 cpio 为 56832 字节，SHA-256 b05d61b34f063e1b92f2984a4f9ccfb5c5128ed7cfbdebcd37928d6081143e98。七项本地保护测试通过，实际构建另检查表身份、校验、字节保留、反编译和归档目录。构建产物仅在设备审查目录，不复制进 Wiki。

运行系统 UART4 状态仍为 0，UART7 console 保持启用。未修改启动文件、保存 U-Boot 环境、重启、运行 SDK 或申请电压。候选只经过离线验证，不证明设备初始化、引脚复用、时钟或通信成功。

[Linux EFI stub](https://docs.kernel.org/admin-guide/efi-stub.html) 和 [U-Boot bootefi](https://docs.u-boot.org/en/v2024.01/usage/cmd/bootefi.html)（2026-09-08 回查）给出 initrd 和加载选项路径。下一步仍需确认本机实际加载路径、取得受控重启确认、仅使用一次性内存启动参数并保留原启动与 COM5 恢复通道；文档支持不等同本机试启动成功。

## E300 UART4 外置桥接链路启动前检查

2026-09-08 登记 · [来源文件](../../test/raw/e300-uart4-preflight-2026-09-08.json) · SHA-256 `3b6dc56055a6917bc06d0dfff50176622a588bdb8a676d5a31c6b23b28f133c6`

[新增观察记录](../../test/raw/e300-uart4-preflight-2026-09-08.json)。首次登记无旧哈希，新哈希见 frontmatter；不覆盖此前 J10 记录。

用户已拔下 J10 与自制板连接，选择外置 USB-UART 桥接器，将 E300 UART4 接维护电脑 COM6，并要求不通时先提示对调 TX/RX。电脑 PnP 确认 Silicon Labs CP210x COM6 状态 OK，但尚未打开串口或发送测试数据。

E300 的 /proc/tty/drivers 已登记 M1000_uart（ttyMT，主设备号 253，次设备号 0-6）；/boot 对应配置中 SERIAL_MTHREADS=y。实际 /dev/ttyMT* 不存在，mthreads-uart 驱动目录仅有 uevent，/proc/tty/driver/M1000_uart 仅有表头，没有端口实例。ttyS0 仍是 UART7 控制台，ttyS1-3 为 unknown 占位项，不能将 ttyS3/4 猜成 UART4。

结论限定为驱动存在但没有可用的 UART0-6 实例，尚不能确定固件描述、设备枚举或引脚复用的具体原因。ACPI 设备路径名称筛选无匹配，不等同完整 AML 分析。这里是收发前的软件阻塞，不是实测零 RX，因此没有要求用户对调线。

[厂商 UART 文档 1.5.0](https://docs.mthreads.com/e300/version-1.5.0/e300-doc-online/hardware_drivers/uart/)（2026-09-08 核查）区分 UART0-6 的 mthreads_serial 驱动和 UART7 的 8250 驱动，需配置控制器及别名；不能用通用串口节点名称代替具体硬件映射。本文 verified 仅指观察成立，不代表链路通过。

未修改内核、固件、启动模式或引脚，未重启、重载控制台模块或运行 SDK。应先确认当前固件的 UART4 启用路径，再进行限时双向收发；如果届时零接收，先按用户要求提示换线。
