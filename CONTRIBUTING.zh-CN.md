# 参与指南

[Русский](CONTRIBUTING.md) · [English (US)](CONTRIBUTING.en-US.md) · [简体中文](CONTRIBUTING.zh-CN.md)

[参考资料](SOURCES.zh-CN.md) · [GitHub Issues](https://github.com/victorh4cked/renegade-poco-f7-redmi-t4p/issues/new) · [Telegram @vh4ck4](https://t.me/vh4ck4)

欢迎独立核查 [S2 复位后的恢复流程](SOURCES.zh-CN.md#recovery)、[内存映射](SOURCES.zh-CN.md#gunyah)和[显示交接](SOURCES.zh-CN.md#display)。请说明机型、固件区域、假设、源码版本链接和预期结果。可附上测试并提交拉取请求。

请使用模拟数据。不要提供镜像、转储、密钥、原始日志、序列号、IMEI 或含账号信息的截图。无需在手机上运行任何代码。

## Python

在仓库根目录运行，使用 Python 3.11 或更高版本。十项测试只需标准库。

```sh
python -m unittest discover -s tools
python tools/guard_timing.py
python tools/entry_trace.py tools/synthetic_entry_signal.csv
```

模拟信号约在 0.55 秒处，相关系数约 0.998。日志测试在内存中生成数据，不包括内部固件检查。

## Display

```sh
cc -std=c11 display/display_model.c -o display-test
./display-test
```

使用 64 位电脑和 C11 编译器。预期显示 G1 并返回 0。仅写入模拟数组。 [guard_display.c](display/guard_display.c) · [GPL-2.0-or-later](display/COPYING)

## EFI probe

[Zig 0.14.1](https://ziglang.org/download/) · [Capstone 5.0.6](https://pypi.org/project/capstone/5.0.6/) · [ram_probe.py](probe/ram_probe.py)

将 Zig 加入 PATH，安装 Capstone 后运行 `python probe/verify_probe.py`。在临时目录中构建，检查 EFI 结构、参考哈希和 HKUB 往返转换，预期拒绝 15 个损坏样本。不会执行 EFI 代码。

## ISO

可选命令 `python tools/inspect_iso.py FILE.iso` 只适用于自己持有的可信介质。读取部分 UDF、PE 和 WIM 字段，仅支持部分 UDF 布局。仓库不含 Windows 文件。

[六次测试与测量数据](SOURCES.zh-CN.md#guard-g1) · [计时测试](tools/test_guard_timing.py)
