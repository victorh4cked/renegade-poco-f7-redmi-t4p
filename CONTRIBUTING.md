# Как помочь Onyx

[Русский](CONTRIBUTING.md) · [English (US)](CONTRIBUTING.en-US.md) · [简体中文](CONTRIBUTING.zh-CN.md)

[Задачи и источники](SOURCES.md) · [Создать issue](https://github.com/victorh4cked/renegade-poco-f7-redmi-t4p/issues/new) · [Telegram @vh4ck4](https://t.me/vh4ck4)

В первую очередь нужны независимые проверки [возврата после S2](SOURCES.md#recovery), [карты памяти](SOURCES.md#gunyah) и [дисплея](SOURCES.md#display). Укажите модель, регион прошивки, проверяемое предположение, ссылку на исходник с версией и ожидаемый результат. Для исправления приложите тест и откройте pull request.

Не присылайте образы, дампы, ключи, сырые журналы, серийные номера, IMEI и снимки с данными аккаунтов. Используйте вымышленные значения. Проект не просит запускать код на телефоне.

## PC-only checks

Use synthetic data only in issues and pull requests. Please include the device variant, source revision, assumptions and a reproducible test. Never upload firmware, raw logs or identifiers.

### Python

Из корня проекта, Python 3.11 или новее. Для этих десяти тестов достаточно стандартной библиотеки.

```sh
python -m unittest discover -s tools
python tools/guard_timing.py
python tools/entry_trace.py tools/synthetic_entry_signal.csv
```

Контрольный результат детектора около 0,55 с при корреляции 0,998. Сигнал искусственный. Тесты анализатора журналов создают данные в памяти. Проверки прошивки из внутреннего набора в эти семь тестов не входят.

### Display

На 64-битном ПК с компилятором C11 выполните `cc -std=c11 display/display_model.c -o display-test`, затем `./display-test`. Модель должна вывести знак G1 и завершиться с кодом 0. В этой версии отрисовка работает только с массивом в памяти ПК. Для [кода отрисовки](display/guard_display.c) сохранена [GPL-2.0-or-later](display/COPYING).

### EFI probe

Для воспроизведения нужны [Zig 0.14.1](https://ziglang.org/download/) в PATH и [Capstone 5.0.6](https://pypi.org/project/capstone/5.0.6/). Запустите `python probe/verify_probe.py`. [Сборщик](probe/ram_probe.py) использует временную папку, сверяет структуру EFI и контейнера HKUB. Проверка ожидает совпадение хеша эталонной сборки и отклонение 15 повреждённых примеров. EFI-код не выполняется.

### ISO

Опциональная проверка собственного доверенного носителя — `python tools/inspect_iso.py FILE.iso`. Скрипт читает отдельные поля UDF, PE и WIM. Поддерживается только часть вариантов UDF. Файлы Windows в проект не входят.

[Шесть запусков и замеры](SOURCES.md#guard-g1) · [Тесты расчёта](tools/test_guard_timing.py)
