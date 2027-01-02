# Renegade Project Poco F7 | Redmi T4P by vh4ck & vibe coding

[Русский](README.md) · [English (US)](README.en-US.md) · [简体中文](README.zh-CN.md)

本项目旨在让搭载骁龙 8s Gen 4 的 POCO F7 和 Redmi Turbo 4 Pro 运行 Windows 11 ARM64。欢迎熟悉 UEFI、Windows on ARM 或高通 SM8735 的开发者参与。

[参与指南](CONTRIBUTING.zh-CN.md) · [全部参考资料](SOURCES.zh-CN.md) · [GitHub Issues](https://github.com/victorh4cked/renegade-poco-f7-redmi-t4p/issues) · [Telegram @vh4ck4](https://t.me/vh4ck4)

## 2027 年 1 月 2 日进度

**Redmi Turbo 4 Pro 六次临时启动后均成功返回 Android。** 未刷写固件。时间差间接支持 Guard 已执行，但在 Android 启动前未确认 G1 标记。尚未证实 Windows 能启动，暂无可安装版本。

[六次测试与测量数据](SOURCES.zh-CN.md#guard-g1) · [Python](tools/guard_timing.py)

共 22 个阶段，已完成 10 个，进行中 4 个，待开展 8 个，**还有 12 个未完成**。各阶段工作量不同。电脑端构建与真机验证分开统计。

- XBL 第 788 条记录显示，单独电源键 S2 硬复位后 RamDump 大小为零，已到达 APPSBL。无法确认 Android 是否启动。
- 第 786 条记录显示，组合键 S2 和两次热复位伴随 TCSR `0x20`、882,564 字节的 RamDump 和异常诊断入口。七条记录中均未见 S3。
- 已发现的清零操作涉及 384 字节，范围不含 TCSR。尚不清楚 S2 后标志位是否清除。
- 内部电脑测试通过 224 项 UB/CN 和 19 项 CN-loader。未累加重复测试。

下一步是完成第 808 条记录后的 UEFI 与哈希核对，确认画面何时被清除以及 Guard 能读取哪个缓冲区。

| 序号 | 阶段 | 状态 | 结果或完成条件 |
| ---: | --- | --- | --- |
| 1 | [设备与引导加载程序](SOURCES.zh-CN.md#android) | ✅ 完成 | 已确认国行 Redmi Turbo 4 Pro，代号 onyx，芯片 SM8735，当前为 A 槽，引导加载程序已解锁。 |
| 2 | [分区备份](SOURCES.zh-CN.md#android) | ✅ 完成 | 已核验两个槽位的 boot、init_boot、vendor_boot 和 dtbo 的 SHA-256。共 448 MiB，不含用户数据。 |
| 3 | [Onyx Lab 0.11](SOURCES.zh-CN.md#uefi) | ✅ 完成 | 已核验镜像哈希、boot v4、BootShim、FD、DTB 和六张 ACPI 表。 |
| 4 | [Android 内存](SOURCES.zh-CN.md#uefi) | ✅ 完成 | 已对照 Mu 源码、设备树和 Android 内存映射。内核启动前的布局需单独验证。 |
| 5 | [OnyxDiag SEC 0.12](SOURCES.zh-CN.md#gunyah) | ✅ 完成 | 已构建不含 DXE 和 UFS 驱动的诊断镜像，并分析关机和复位流程。 |
| 6 | [HakiOS 与 RamLab](SOURCES.zh-CN.md#ramlab) | ✅ 完成 | 已复现 EFI 应用和 HKUB 容器构建，全部 15 个损坏样本均被拒绝。 |
| 7 | [内存版 U-Boot](SOURCES.zh-CN.md#ramlab) | ✅ 完成 | 已构建含 OnyxProbe.efi 的 ARM64 版本，移除 UFS、SCSI 和磁盘扫描，并完成国行 ABL 初步适配。 |
| 8 | [Windows 安装介质](SOURCES.zh-CN.md#windows) | ✅ 完成 | 已在电脑上检查两个 ISO 中的 EFI 加载程序和 ARM64 镜像。 |
| 9 | [电脑端 Guard G1 v4](SOURCES.zh-CN.md#display) | ✅ 完成 | 已构建 172,032 字节的容器。检查了头部、布局计算和 DTB/DTBO 选择逻辑。绘制已关闭。 |
| 10 | [启动日志](SOURCES.zh-CN.md#recovery) | ✅ 完成 | 两次读取 XBL 第 783–789 条记录，区分了硬复位和热复位流程。 |
| 11 | [异常恢复](SOURCES.zh-CN.md#guard-g1) | 🔎 进行中 | 已验证从 Android 和原厂 Fastboot 通过 S2 返回。尚未验证 Guard 卡死后的恢复。 |
| 12 | [内存交接](SOURCES.zh-CN.md#gunyah) | 🔎 进行中 | 核实 ABL 缓冲区、预留内存、Gunyah 权限以及是否存在意外的 UFS 写入。 |
| 13 | [Guard 入口指示](SOURCES.zh-CN.md#guard-g1) | 🔎 进行中 | 已在 Android 和 ARM64 模拟器中验证 G1。尚未确定 Android 启动前的活动显示缓冲区。 |
| 14 | [首次内存测试](SOURCES.zh-CN.md#guard-g1) | 🔎 进行中 | 六次均返回 Android。仍需独立确认 Guard 入口并完成最终哈希核验。 |
| 15 | [真机 UEFI](SOURCES.zh-CN.md#uefi) | ⏳ 待开展 | 验证 EFI 应用可重复启动并获取固件内存映射。 |
| 16 | [WinPE](SOURCES.zh-CN.md#windows) | ⏳ 待开展 | 检查 USB 主机模式、外部介质和 Windows Boot Manager，直至进入 WinPE。 |
| 17 | [Windows 平台](SOURCES.zh-CN.md#windows) | ⏳ 待开展 | 检查 ACPI、定时器、中断、显示、输入和目标存储访问。 |
| 18 | [Windows 11 桌面](SOURCES.zh-CN.md#windows) | ⏳ 待开展 | 进入 ARM64 桌面并在正常关机后重复验证。 |
| 19 | [驱动与稳定性](SOURCES.zh-CN.md#windows) | ⏳ 待开展 | 测试图形、音频、网络、电源、充电、温度、睡眠和唤醒，记录限制。 |
| 20 | [恢复 Android](SOURCES.zh-CN.md#recovery) | ⏳ 待开展 | 验证完整恢复流程以及测试后的数据完整性。 |
| 21 | [单独验证 POCO F7](SOURCES.zh-CN.md#android) | ⏳ 待开展 | 核对国际版固件，重复硬件测试并按机型分别报告结果。 |
| 22 | [首次发布](SOURCES.zh-CN.md#windows) | ⏳ 待开展 | 准备构建产物、安装和恢复指南、兼容性表、已知问题和 SHA-256 校验值。发布需另行决定。 |

## 工作记录

- 12 月 29 日 — 对照真机与源码，准备诊断版本，研究 HakiOS，检查 ARM64 ISO。
- 12 月 30 日 — 研究早期启动、显示和复位，检查 G1 v4 及错误后的 USB 恢复限制。
- 12 月 31 日 — 读取 Redmi 的 XBL 记录，对比 S2 路径，明确首次启动前的待验证事项。
- 2027 年 1 月 1–2 日 — 完成六次临时启动，对比 ADB 恢复时间并分析帧缓冲区偏移假设。
