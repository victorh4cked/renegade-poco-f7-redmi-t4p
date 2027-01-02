# Sources and open questions

[Русский](SOURCES.md) · [English (US)](SOURCES.en-US.md) · [简体中文](SOURCES.zh-CN.md)

[Roadmap](README.en-US.md) · [PC tests](CONTRIBUTING.en-US.md) · [Telegram @vh4ck4](https://t.me/vh4ck4)

Upstream code provides context. Device findings are summarized without identifiers. Raw logs and partition images stay local.

## Android

[IBootControl](https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/main/boot/aidl/android/hardware/boot/IBootControl.aidl) · [Android boot reason](https://source.android.com/docs/core/architecture/bootloader/boot-reason) · [Xiaomi](https://www.mi.com/service/support/startup) · [Linux ARM64](https://docs.kernel.org/arch/arm64/booting.html)

Observations apply to the Redmi Turbo 4 Pro CN running HyperOS OS4.0.4.0.XOLCNXM. Android state cannot establish pre-kernel conditions. The POCO F7 requires independent validation.

## UEFI

[Mu-Silicium](https://github.com/Project-Silicium/Mu-Silicium) · [pudding-uefi](https://github.com/river499/pudding-uefi/tree/c1244572e0b1f52c94f6893864a92b66576797a6) · [Mu-Silicium afbb34f](https://github.com/Project-Silicium/Mu-Silicium/tree/afbb34fc538b63ded6b767e644f800c55313e854) · [Microsoft Mu BaseCore e6a6ed8](https://github.com/microsoft/mu_basecore/tree/e6a6ed8c952a8562f220365c5a45259b2b105657)

We checked platform definitions, memory layout and early initialization against Mu. The range checks draw on pudding-uefi without reusing its addresses. Platform references mention these developers without implying their participation.

[Gustave Monce](https://github.com/gus33000/) · [N1kroks](https://github.com/N1kroks) · [Robotix22](https://github.com/Robotix22/) · [sunflower2333](https://github.com/sunflower2333/)

## RamLab

[HakiOS](https://github.com/defixoff/hakios-onyx-27.2/tree/90766d16d685174710875e314e3dc6eccda0c4ba) · [U-Boot env](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/devices/onyx/u-boot/files/board/qualcomm/hakios-onyx.env) · [Onyx DTS](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/devices/onyx/u-boot/files/dts/upstream/src/arm64/qcom/sm8735-onyx.dts) · [HKUB](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/tools/mkubootimg.py) · [U-Boot v2026.07](https://github.com/u-boot/u-boot/tree/v2026.07) · [Alpine ARM64](https://dl-cdn.alpinelinux.org/alpine/v3.22/main/aarch64/)

HakiOS scans storage before starting EFI. The [test](probe/verify_probe.py) only builds and packages [Probe.S](probe/Probe.S) locally. Device acceptance remains unverified.

## Gunyah

[vCPU ARM64](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/interfaces/vcpu/aarch64/vcpu.tc) · [vCPU](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/interfaces/vcpu/vcpu.tc) · [Watchdog](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/misc/watchdog/src/watchdog.c#L66-L117) · [PSCI](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/vm/psci/src/psci_common.c#L819-L853) · [RM types](https://github.com/quic/gunyah-resource-manager/blob/99880210df63a632ed1dd4922827f852303d0d99/include/rm_types.h#L8-L12) · [HLOS](https://github.com/quic/gunyah-resource-manager/blob/99880210df63a632ed1dd4922827f852303d0d99/src/vm_creation/hlos_vm.c#L781-L806)

[SCM](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/firmware/qcom_scm.c) · [DLOAD](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/power/reset/qcom-dload-mode.c) · [QCOM WDT](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/soc/qcom/qcom_wdt_core.c) · [Gunyah WDT](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/virt/gunyah/gh_virt_wdt.c) · [LWN](https://lwn.net/Articles/1036736/)

Verify memory ownership at handoff and timer availability before kernel startup. Android watchdog activity does not establish recovery from Guard.

## Recovery

[PON](https://android.googlesource.com/kernel/msm/%2B/1c0708784ef48d42037e28e160643676794f86ce/drivers/platform/msm/qpnp-power-on.c) · [PON bindings](https://android.googlesource.com/kernel/msm/%2B/refs/heads/android-msm-sunfish-4.14-android12/Documentation/devicetree/bindings/input/qpnp-power-on.txt) · [Qualcomm QCS9100](https://github.com/qualcomm-linux/qcom-ptool/blob/main/platforms/qcs9100-ride-sx/ufs/partitions.conf) · [Python](tools/g1_log_media.py) · [Synthetic tests](tools/test_g1_log_media.py)

QCS9100 is a different platform. Among seven records, 786 entered diagnostics and 788 reached APPSBL with zero RamDump bytes. We need TCSR, PMIC SDAM and the input result from the same boot. This models the first event with an empty queue. It is not a procedure.

| Input after SDAM merge | ScanCode | New request |
|---|---|---|
| None | — | — |
| Power | 0x102 | — |
| Vol− | 2 | Fastboot |
| Power + Vol− | 8 | Fastboot |
| Vol+ | 1 | Recovery |
| Power + Vol+ | 5 | Recovery |
| Vol+ & Vol− ± Power | 0x17 | — |

No new request does not guarantee a normal boot. Timing can change the first event. Who populates SDAM, and what value reaches ABL after S2? Documentation and synthetic examples are welcome.

## Display

[Model](display/display_model.c) · [Renderer](display/guard_display.c) · [G1](display/G1-preview.svg) · [Detector](tools/entry_trace.py) · [Tests](tools/test_entry_signal.py) · [CSV](tools/synthetic_entry_signal.csv)

Check whether O10U scanout continues after DisplayDxe exits. The Android surface at 1280 × 2772 with a 5120-byte stride needs 14,192,640 bytes, exceeding 8 MiB. Early boot may use different geometry.

## Windows

[Windows 11 ARM64](https://www.microsoft.com/software-download/windows11arm64) · [ISO](tools/inspect_iso.py) · [ARM64 drivers](https://learn.microsoft.com/windows-hardware/drivers/develop/building-arm64-drivers)

Both local ISOs contained ARM64 loaders. WinPE, desktop, drivers and restoration still await hardware testing.

## Guard G1

January 1–2, 2027 · Redmi Turbo 4 Pro CN. Times in milliseconds from Fastboot port loss to confirmed ADB and completed Android startup.

| XBL | ADB | Android | Trial |
|---|---:|---:|---|
| 797–798 | 23727 | 42015 | Control A · 3250 ms |
| 799–800 | 20750 | 38306 | Control B · 250 ms |
| 801–802 | 21246 | 37588 | G1 not confirmed |
| 803–804 | 26748 | 43793 | RGB sample |
| 805–806 | 24194 | 41315 | Two addresses |
| 807–808 | 24234 | 41673 | Logo search |

**Recovery.** S2 controls took 38.446 s from Android (794) and 37.251 s from stock Fastboot (796). All six subsequent trials returned to Android on slot A with PSHOLD Hard Reset and zero RamDump bytes. Checked hashes matched before the final trial. Post-808 verification is pending. These trials did not simulate a Guard hang.

**Timer.** Reducing the configured delay by 3,000 ms brought ADB back 2,977 ms earlier. This strongly suggests Guard ran, with one trial per variant. The [calculation](tools/guard_timing.py) subtracts two control baselines of 20,477 and 20,500 ms. For 808, an earlier unidentified USB event gives 3,170 and 3,147 ms instead of 3,757 and 3,734 ms. All estimates are closer to the 3,250 ms marker than to 0 or 6,500 ms.

**Display.** Android preview checks covered 55,296 [G1 pixels](display/G1-preview.svg). ARM64 emulation in [Unicorn](https://www.unicorn-engine.org/) matched the reference. Early boot visibility remains unconfirmed. Timing for two candidate addresses and 120,689 offsets is consistent with zero samples. A simple logo offset at a 5,120-byte stride is unlikely. ClearScreen, another surface layout or restricted guest access could explain the result. We need evidence before and after ExitBootServices.

[10 public tests and PC instructions](CONTRIBUTING.en-US.md) · 243 internal checks (224 UB/CN and 19 CN-loader). Public tests are counted separately.
