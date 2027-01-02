# Renegade Project Poco F7 | Redmi T4P by vh4ck & vibe coding

[Русский](README.md) · [English (US)](README.en-US.md) · [简体中文](README.zh-CN.md)

An independent effort to run Windows 11 ARM64 on the POCO F7 and Redmi Turbo 4 Pro with Snapdragon 8s Gen 4. We welcome help from UEFI, Windows on ARM and Qualcomm SM8735 developers.

[How to contribute](CONTRIBUTING.en-US.md) · [All sources](SOURCES.en-US.md) · [GitHub Issues](https://github.com/victorh4cked/renegade-poco-f7-redmi-t4p/issues) · [Telegram @vh4ck4](https://t.me/vh4ck4)

## January 2, 2027

**Android returned after all six temporary boots on the Redmi Turbo 4 Pro.** No firmware was flashed. Timing suggests Guard ran, but the G1 indicator was not confirmed before Android started. Windows has no confirmed boot or installable build.

[Six trials and measurements](SOURCES.en-US.md#guard-g1) · [Python](tools/guard_timing.py)

Of 22 milestones, 10 are complete, 4 are in progress and 8 are planned. **12 remain open.** Milestones vary in effort. PC builds and on-device tests count separately.

- XBL record 788 shows a power-key S2 hard reset, zero RamDump bytes and handoff to APPSBL. It does not establish that Android started.
- Record 786 shows a combined S2 and two warm resets with TCSR `0x20`, an 882,564-byte RamDump and entry into diagnostics. None of the seven records showed S3.
- The observed 384-byte clear falls outside TCSR. Flag retention after S2 remains unknown.
- Internal PC suites passed 224 UB/CN tests and 19 CN-loader tests. Repeat runs are counted once.

Next, complete the UEFI and hash checks after record 808 and determine when the frame is cleared and which buffer Guard can see.

| # | Milestone | Status | Result or acceptance criteria |
| ---: | --- | --- | --- |
| 1 | [Device and bootloader](SOURCES.en-US.md#android) | ✅ Done | Confirmed Redmi Turbo 4 Pro CN, onyx, SM8735, slot A and unlocked bootloader. |
| 2 | [Backups](SOURCES.en-US.md#android) | ✅ Done | Verified SHA-256 for boot, init_boot, vendor_boot and dtbo on both slots. The 448 MiB backup excludes user data. |
| 3 | [Onyx Lab 0.11](SOURCES.en-US.md#uefi) | ✅ Done | Checked the image hash, boot v4, BootShim, FD, DTB and six ACPI tables. |
| 4 | [Android memory](SOURCES.en-US.md#uefi) | ✅ Done | Compared Mu sources, the live device tree and the Android memory map. Early boot is a separate check. |
| 5 | [OnyxDiag SEC 0.12](SOURCES.en-US.md#gunyah) | ✅ Done | Built a diagnostic image without DXE or UFS drivers and reviewed shutdown and reset paths. |
| 6 | [HakiOS and RamLab](SOURCES.en-US.md#ramlab) | ✅ Done | Reproduced the EFI app and HKUB container. All 15 malformed samples were rejected. |
| 7 | [RAM-only U-Boot](SOURCES.en-US.md#ramlab) | ✅ Done | Built an ARM64 variant with OnyxProbe.efi, no UFS, SCSI or disk scanning. Prepared CN ABL support. |
| 8 | [Windows media](SOURCES.en-US.md#windows) | ✅ Done | Checked the EFI loader and ARM64 images in two ISOs on a PC. |
| 9 | [Guard G1 v4 on PC](SOURCES.en-US.md#display) | ✅ Done | Built a 172,032-byte container. Checked its header, placement calculations and DTB/DTBO selection. Rendering disabled. |
| 10 | [Boot logs](SOURCES.en-US.md#recovery) | ✅ Done | Read XBL records 783–789 twice and distinguished hard and warm reset paths. |
| 11 | [Recovery](SOURCES.en-US.md#guard-g1) | 🔎 In progress | S2 tested from Android and stock Fastboot. Recovery from a Guard hang remains untested. |
| 12 | [Memory handoff](SOURCES.en-US.md#gunyah) | 🔎 In progress | Verify ABL buffers, reserved RAM, Gunyah permissions and absence of unexpected UFS writes. |
| 13 | [Guard entry indicator](SOURCES.en-US.md#guard-g1) | 🔎 In progress | Verified G1 in Android and ARM64 emulation. The active pre-Android surface remains unknown. |
| 14 | [First RAM test](SOURCES.en-US.md#guard-g1) | 🔎 In progress | Six returns to Android. Independent entry evidence and final hash checks remain open. |
| 15 | [On-device UEFI](SOURCES.en-US.md#uefi) | ⏳ Planned | Repeat EFI app startup and retrieve the firmware memory map. |
| 16 | [WinPE](SOURCES.en-US.md#windows) | ⏳ Planned | Check USB host mode, external media and Windows Boot Manager through WinPE startup. |
| 17 | [Windows platform](SOURCES.en-US.md#windows) | ⏳ Planned | Check ACPI, timers, interrupts, display, input and target storage access. |
| 18 | [Windows 11 desktop](SOURCES.en-US.md#windows) | ⏳ Planned | Reach the ARM64 desktop and repeat after a normal shutdown. |
| 19 | [Drivers and stability](SOURCES.en-US.md#windows) | ⏳ Planned | Test graphics, audio, networking, power, charging, thermals, sleep and wake. Record limitations. |
| 20 | [Android restore](SOURCES.en-US.md#recovery) | ⏳ Planned | Verify the full recovery procedure and data integrity after a test cycle. |
| 21 | [POCO F7 validation](SOURCES.en-US.md#android) | ⏳ Planned | Check global firmware separately and repeat hardware tests. Report results by model. |
| 22 | [First release](SOURCES.en-US.md#windows) | ⏳ Planned | Prepare a build, installation and recovery guides, compatibility matrix, known issues and SHA-256 checksums. Release requires a separate decision. |

## Work log

- Dec 29 — Compared the device with upstream code, built diagnostic prototypes, reviewed HakiOS and checked the ARM64 ISOs.
- Dec 30 — Reviewed early boot, display and resets. Checked G1 v4 and USB recovery limitations after errors.
- Dec 31 — Read XBL records from the Redmi, compared S2 paths and identified missing evidence for the first boot.
- Jan 1–2, 2027 — Ran six temporary boot trials, compared ADB return times and evaluated a possible framebuffer offset.
