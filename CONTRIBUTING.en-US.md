# Contributing to Onyx

[Русский](CONTRIBUTING.md) · [English (US)](CONTRIBUTING.en-US.md) · [简体中文](CONTRIBUTING.zh-CN.md)

[Sources](SOURCES.en-US.md) · [GitHub Issues](https://github.com/victorh4cked/renegade-poco-f7-redmi-t4p/issues/new) · [Telegram @vh4ck4](https://t.me/vh4ck4)

Please review [S2 recovery](SOURCES.en-US.md#recovery), [memory ownership](SOURCES.en-US.md#gunyah) or [display handoff](SOURCES.en-US.md#display). Include the model, firmware region, hypothesis, source revision link and expected result. Add a test when submitting a pull request.

Use synthetic data. Keep images, dumps, keys, raw logs, serial numbers, IMEIs and account screenshots private. No phone execution is requested.

## Python

Run from the repository root with Python 3.11 or later. These ten tests use the standard library.

```sh
python -m unittest discover -s tools
python tools/guard_timing.py
python tools/entry_trace.py tools/synthetic_entry_signal.csv
```

Expect a synthetic match near 0.55 seconds with a correlation of 0.998. Log fixtures are generated in memory. The internal firmware checks are separate.

## Display

```sh
cc -std=c11 display/display_model.c -o display-test
./display-test
```

Use a 64-bit PC and C11 compiler. Expect G1 and exit code 0. Only a simulated array is written. [guard_display.c](display/guard_display.c) · [GPL-2.0-or-later](display/COPYING)

## EFI probe

[Zig 0.14.1](https://ziglang.org/download/) · [Capstone 5.0.6](https://pypi.org/project/capstone/5.0.6/) · [ram_probe.py](probe/ram_probe.py)

Put Zig on PATH, install Capstone and run `python probe/verify_probe.py`. The temporary build checks the EFI structure, reference digest and HKUB round trip. Expect 15 malformed samples to be rejected. No EFI code runs.

## ISO

Optionally run `python tools/inspect_iso.py FILE.iso` on your own trusted media. It reads selected UDF, PE and WIM fields and supports a limited set of UDF layouts. Windows files are excluded.

[Six trials and measurements](SOURCES.en-US.md#guard-g1) · [Timing tests](tools/test_guard_timing.py)
