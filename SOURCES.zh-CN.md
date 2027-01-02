# 参考资料与待解决问题

[Русский](SOURCES.md) · [English (US)](SOURCES.en-US.md) · [简体中文](SOURCES.zh-CN.md)

[项目计划](README.zh-CN.md) · [电脑端测试](CONTRIBUTING.zh-CN.md) · [Telegram @vh4ck4](https://t.me/vh4ck4)

外部源码仅用于对照。设备观察结果已经脱敏，原始日志和分区镜像保留在本地。

## Android

[IBootControl](https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/main/boot/aidl/android/hardware/boot/IBootControl.aidl) · [Android boot reason](https://source.android.com/docs/core/architecture/bootloader/boot-reason) · [Xiaomi](https://www.mi.com/service/support/startup) · [Linux ARM64](https://docs.kernel.org/arch/arm64/booting.html)

观察设备为国行 Redmi Turbo 4 Pro，HyperOS OS4.0.4.0.XOLCNXM。Android 内的状态不能直接代表内核启动前的状态。POCO F7 需独立验证。

## UEFI

[Mu-Silicium](https://github.com/Project-Silicium/Mu-Silicium) · [pudding-uefi](https://github.com/river499/pudding-uefi/tree/c1244572e0b1f52c94f6893864a92b66576797a6) · [Mu-Silicium afbb34f](https://github.com/Project-Silicium/Mu-Silicium/tree/afbb34fc538b63ded6b767e644f800c55313e854) · [Microsoft Mu BaseCore e6a6ed8](https://github.com/microsoft/mu_basecore/tree/e6a6ed8c952a8562f220365c5a45259b2b105657)

使用 Mu 核对平台、内存布局和早期初始化。借鉴 pudding-uefi 的区域边界检查方法，未套用其他平台的地址。以下人员在平台资料中被提及，不代表他们参与本项目。

[Gustave Monce](https://github.com/gus33000/) · [N1kroks](https://github.com/N1kroks) · [Robotix22](https://github.com/Robotix22/) · [sunflower2333](https://github.com/sunflower2333/)

## RamLab

[HakiOS](https://github.com/defixoff/hakios-onyx-27.2/tree/90766d16d685174710875e314e3dc6eccda0c4ba) · [U-Boot env](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/devices/onyx/u-boot/files/board/qualcomm/hakios-onyx.env) · [Onyx DTS](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/devices/onyx/u-boot/files/dts/upstream/src/arm64/qcom/sm8735-onyx.dts) · [HKUB](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/tools/mkubootimg.py) · [U-Boot v2026.07](https://github.com/u-boot/u-boot/tree/v2026.07) · [Alpine ARM64](https://dl-cdn.alpinelinux.org/alpine/v3.22/main/aarch64/)

HakiOS 在 EFI 启动前扫描存储设备。[测试](probe/verify_probe.py)仅在电脑上构建和封装 [Probe.S](probe/Probe.S)，尚未确认手机加载程序是否接受该容器。

## Gunyah

[vCPU ARM64](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/interfaces/vcpu/aarch64/vcpu.tc) · [vCPU](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/interfaces/vcpu/vcpu.tc) · [Watchdog](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/misc/watchdog/src/watchdog.c#L66-L117) · [PSCI](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/vm/psci/src/psci_common.c#L819-L853) · [RM types](https://github.com/quic/gunyah-resource-manager/blob/99880210df63a632ed1dd4922827f852303d0d99/include/rm_types.h#L8-L12) · [HLOS](https://github.com/quic/gunyah-resource-manager/blob/99880210df63a632ed1dd4922827f852303d0d99/src/vm_creation/hlos_vm.c#L781-L806)

[SCM](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/firmware/qcom_scm.c) · [DLOAD](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/power/reset/qcom-dload-mode.c) · [QCOM WDT](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/soc/qcom/qcom_wdt_core.c) · [Gunyah WDT](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/virt/gunyah/gh_virt_wdt.c) · [LWN](https://lwn.net/Articles/1036736/)

需核实交接时的内存归属以及内核启动前能否使用定时器。Android 的看门狗不能证明 Guard 异常后可以恢复。

## Recovery

[PON](https://android.googlesource.com/kernel/msm/%2B/1c0708784ef48d42037e28e160643676794f86ce/drivers/platform/msm/qpnp-power-on.c) · [PON bindings](https://android.googlesource.com/kernel/msm/%2B/refs/heads/android-msm-sunfish-4.14-android12/Documentation/devicetree/bindings/input/qpnp-power-on.txt) · [Qualcomm QCS9100](https://github.com/qualcomm-linux/qcom-ptool/blob/main/platforms/qcs9100-ride-sx/ufs/partitions.conf) · [Python](tools/g1_log_media.py) · [模拟测试](tools/test_g1_log_media.py)

QCS9100 仅供对照。七条记录中，第 786 条进入异常诊断，第 788 条到达 APPSBL，RamDump 为零。需在同一次启动中关联 TCSR、PMIC SDAM 和输入处理结果。下表模拟空队列的首次事件，不是操作指南。

| 合并 SDAM 后的输入 | ScanCode | 新请求 |
|---|---|---|
| 无 | — | — |
| 电源 | 0x102 | — |
| Vol− | 2 | Fastboot |
| Power + Vol− | 8 | Fastboot |
| Vol+ | 1 | Recovery |
| Power + Vol+ | 5 | Recovery |
| Vol+ & Vol− ± Power | 0x17 | — |

无新请求也不能保证正常启动。按键时序可能改变首个事件。谁写入 SDAM？S2 后 ABL 读到了什么值？欢迎提供文档或模拟数据。

## Display

[Model](display/display_model.c) · [Renderer](display/guard_display.c) · [G1](display/G1-preview.svg) · [Detector](tools/entry_trace.py) · [Tests](tools/test_entry_signal.py) · [CSV](tools/synthetic_entry_signal.csv)

需确认 DisplayDxe 退出后 O10U 是否仍在扫描显示缓冲区。Android 的 1280 × 2772、行跨度 5120 字节需要 14,192,640 字节，超过 8 MiB。早期配置可能不同。

## Windows

[Windows 11 ARM64](https://www.microsoft.com/software-download/windows11arm64) · [ISO](tools/inspect_iso.py) · [ARM64 drivers](https://learn.microsoft.com/windows-hardware/drivers/develop/building-arm64-drivers)

两个本地 ISO 均包含 ARM64 加载程序。尚无真机 WinPE、桌面、驱动或恢复测试结果。

## Guard G1

2027 年 1 月 1–2 日 · 国行 Redmi Turbo 4 Pro。从 Fastboot 端口消失到确认 ADB 和 Android 启动完成的时间，单位为毫秒。

| XBL | ADB | Android | 测试 |
|---|---:|---:|---|
| 797–798 | 23727 | 42015 | 对照 A · 3250 ms |
| 799–800 | 20750 | 38306 | 对照 B · 250 ms |
| 801–802 | 21246 | 37588 | 未确认 G1 |
| 803–804 | 26748 | 43793 | RGB 采样 |
| 805–806 | 24194 | 41315 | 两个地址 |
| 807–808 | 24234 | 41673 | 查找标志 |

**恢复。** S2 对照测试从 Android（794）返回耗时 38.446 秒，从原厂 Fastboot（796）返回耗时 37.251 秒。随后六次测试均在 A 槽返回 Android，记录为 PSHOLD 硬复位，RamDump 为 0 字节。最后一次测试前所核验的哈希一致。第 808 条记录后的核验尚未完成。这些测试未模拟 Guard 卡死。

**计时。** 设定延迟缩短 3000 毫秒后，ADB 提前了 2977 毫秒恢复。这是支持 Guard 已执行的有力间接证据，每种方案仅试验一次。[计算脚本](tools/guard_timing.py)分别减去 20477 和 20500 毫秒的对照基线。第 808 条记录若采用较早的未识别 USB 事件，估算值从 3757 和 3734 变为 3170 和 3147 毫秒。相较于 0 或 6500 毫秒，均更接近 3250 毫秒标记。

**显示。** Android 预览验证了 [G1 图案](display/G1-preview.svg)的 55296 个像素。[Unicorn](https://www.unicorn-engine.org/) 中的 ARM64 模拟结果与参考一致。尚未确认早期启动画面。两个候选地址和 120689 个偏移的计时结果与采样值为零相符。行跨度为 5120 字节时，单纯的标志偏移不太可能。ClearScreen 清屏、其他缓冲区布局或客户机访问受限均有可能。仍需对比 ExitBootServices 前后的状态。

[10 项公开测试与电脑端指南](CONTRIBUTING.zh-CN.md) · 内部测试共 243 项（UB/CN 224 项，CN-loader 19 项）。公开测试另计。
