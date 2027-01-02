# Источники и открытые вопросы

[Русский](SOURCES.md) · [English (US)](SOURCES.en-US.md) · [简体中文](SOURCES.zh-CN.md)

[План проекта](README.md) · [Проверки на ПК](CONTRIBUTING.md) · [Telegram @vh4ck4](https://t.me/vh4ck4)

Внешние ссылки ведут к исходникам, с которыми мы сверялись. Они не подтверждают поведение конкретной прошивки. Для наблюдений на Redmi приведены обезличенные результаты. Полные журналы и образы разделов остаются локально.

## Android

[Контракт IBootControl](https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/main/boot/aidl/android/hardware/boot/IBootControl.aidl) · [Причины загрузки Android](https://source.android.com/docs/core/architecture/bootloader/boot-reason) · [Поддержка Xiaomi](https://www.mi.com/service/support/startup) · [Вход в ядро ARM64](https://docs.kernel.org/arch/arm64/booting.html)

Версия для наблюдений — Redmi Turbo 4 Pro CN, HyperOS OS4.0.4.0.XOLCNXM. Состояние из работающего Android нельзя автоматически переносить на стадию до запуска ядра. Для POCO F7 нужна отдельная проверка.

## UEFI

- [Project Silicium](https://github.com/Project-Silicium/Mu-Silicium) · [срез Mu-Silicium](https://github.com/Project-Silicium/Mu-Silicium/tree/afbb34fc538b63ded6b767e644f800c55313e854) · [Microsoft Mu BaseCore](https://github.com/microsoft/mu_basecore/tree/e6a6ed8c952a8562f220365c5a45259b2b105657). Сверяли описание платформы Onyx, карту памяти и раннюю инициализацию.
- [pudding-uefi](https://github.com/river499/pudding-uefi/tree/c1244572e0b1f52c94f6893864a92b66576797a6) подсказал способ проверять границы именованных областей. Адреса другой платформы не переносились.
- В материалах по платформе также упомянуты [Gustave Monce](https://github.com/gus33000/), [N1kroks](https://github.com/N1kroks), [Robotix22](https://github.com/Robotix22/) и [sunflower2333](https://github.com/sunflower2333/). Эти ссылки не означают участия в нашем проекте.

## RamLab

[HakiOS для Onyx](https://github.com/defixoff/hakios-onyx-27.2/tree/90766d16d685174710875e314e3dc6eccda0c4ba) · [окружение U-Boot](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/devices/onyx/u-boot/files/board/qualcomm/hakios-onyx.env) · [дерево устройства](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/devices/onyx/u-boot/files/dts/upstream/src/arm64/qcom/sm8735-onyx.dts) · [формат контейнера](https://github.com/defixoff/hakios-onyx-27.2/blob/90766d16d685174710875e314e3dc6eccda0c4ba/tools/mkubootimg.py) · [U-Boot v2026.07](https://github.com/u-boot/u-boot/tree/v2026.07) · [пакеты Alpine ARM64](https://dl-cdn.alpinelinux.org/alpine/v3.22/main/aarch64/)

В HakiOS обнаружили сканирование накопителей до запуска EFI. Поэтому [тест приложения](probe/verify_probe.py) проверяет только локальную сборку и упаковку [Probe.S](probe/Probe.S). Приём контейнера загрузчиком телефона не подтверждён.

## Gunyah

- Гипервизор — [vCPU AArch64](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/interfaces/vcpu/aarch64/vcpu.tc), [общий интерфейс vCPU](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/interfaces/vcpu/vcpu.tc), [watchdog](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/misc/watchdog/src/watchdog.c#L66-L117), [PSCI](https://github.com/quic/gunyah-hypervisor/blob/bed2973c2b70b795c71e11581471cee6b11484aa/hyp/vm/psci/src/psci_common.c#L819-L853).
- Resource Manager — [типы виртуальных машин](https://github.com/quic/gunyah-resource-manager/blob/99880210df63a632ed1dd4922827f852303d0d99/include/rm_types.h#L8-L12), [создание HLOS](https://github.com/quic/gunyah-resource-manager/blob/99880210df63a632ed1dd4922827f852303d0d99/src/vm_creation/hlos_vm.c#L781-L806).
- Ядро SM8735 — [SCM](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/firmware/qcom_scm.c), [режим выгрузки](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/power/reset/qcom-dload-mode.c), [watchdog Qualcomm](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/soc/qcom/qcom_wdt_core.c), [виртуальный watchdog](https://github.com/xiaomi-onyx-dev/android_kernel_xiaomi_sm8735/blob/09a5a2714470988d6a84f4b3677754af1479b037/drivers/virt/gunyah/gh_virt_wdt.c). Дополнительно — [разбор LWN](https://lwn.net/Articles/1036736/).

Нужны данные о владельцах памяти при передаче управления и доступности таймера до старта ядра. Работа watchdog в Android не подтверждает аварийный возврат из Guard.

## Recovery

[Драйвер PON](https://android.googlesource.com/kernel/msm/%2B/1c0708784ef48d42037e28e160643676794f86ce/drivers/platform/msm/qpnp-power-on.c) · [описание параметров PON](https://android.googlesource.com/kernel/msm/%2B/refs/heads/android-msm-sunfish-4.14-android12/Documentation/devicetree/bindings/input/qpnp-power-on.txt) · [пример разметки Qualcomm для другой платформы](https://github.com/qualcomm-linux/qcom-ptool/blob/main/platforms/qcs9100-ride-sx/ufs/partitions.conf) · [анализатор меток](tools/g1_log_media.py) · [синтетические проверки](tools/test_g1_log_media.py)

Из семи записей XBL в №786 виден переход к аварийной диагностике. В №788 загрузка после одиночного S2 дошла до APPSBL без RamDump. Конечный режим неизвестен. Для вывода о возврате в Android не хватает связи между состоянием TCSR, данными PMIC SDAM и результатом обработки ввода в одном старте.

### Кнопки после сброса

Статическая модель первого события при пустой очереди. Это не инструкция по нажатию кнопок.

| Вход после объединения с SDAM | ScanCode | Что запрашивает клавиша в ABL |
|---|---|---|
| Нет нажатия | нет события | нет нового запроса |
| Питание | 0x102 | нет нового запроса |
| Громкость вниз | 2 | Fastboot |
| Питание и громкость вниз | 8 | Fastboot |
| Громкость вверх | 1 | Recovery |
| Питание и громкость вверх | 5 | Recovery |
| Обе громкости с питанием или без | 0x17 | нет нового запроса в проверенной ветке |

Последняя строка не даёт способа гарантировать обычную загрузку. Раздельные во времени нажатия могут дать одиночное событие раньше комбинации.

Открытый вопрос — кто заполняет SDAM и какое значение видит ABL после S2. Пригодятся ссылки на документацию или тестовые примеры с вымышленными данными.

## Display

[Модель дисплея](display/display_model.c) · [отрисовка](display/guard_display.c) · [пример G1](display/G1-preview.svg) · [детектор сигнала](tools/entry_trace.py) · [тесты](tools/test_entry_signal.py) · [синтетический CSV](tools/synthetic_entry_signal.csv)

Для O10U нужно подтвердить активное сканирование поверхности после выхода из DisplayDxe. Буфер Android 1280 × 2772 при шаге 5120 байт требует 14 192 640 байт. Резерв 8 МиБ для такой геометрии мал. Конфигурация до запуска Android может отличаться.

## Windows

[Windows 11 ARM64 от Microsoft](https://www.microsoft.com/software-download/windows11arm64) · [локальная проверка ISO](tools/inspect_iso.py) · [документация по драйверам ARM64](https://learn.microsoft.com/windows-hardware/drivers/develop/building-arm64-drivers)

Два локальных образа содержали загрузчик ARM64. Запуск WinPE, рабочий стол, драйверы и восстановление остаются планом. Для этих этапов пока нет результатов с устройства.

## Guard G1

1–2 января 2027 · Redmi Turbo 4 Pro CN. Время в миллисекундах от исчезновения порта Fastboot до подтверждения ADB и завершения загрузки Android.

| XBL | ADB | Android | Проверка |
|---|---:|---:|---|
| 797–798 | 23727 | 42015 | Контроль A · 3250 ms |
| 799–800 | 20750 | 38306 | Контроль B · 250 ms |
| 801–802 | 21246 | 37588 | Знак G1 не подтверждён |
| 803–804 | 26748 | 43793 | Выборка RGB |
| 805–806 | 24194 | 41315 | Два адреса |
| 807–808 | 24234 | 41673 | Поиск логотипа |

**Возврат.** Контрольный S2 из Android (№794) занял 38,446 с, из штатного Fastboot (№796) — 37,251 с. Во всех шести последующих испытаниях Android загрузился в слоте A, PSHOLD Hard Reset, RamDump 0 байт. Проверенные хеши совпадали до последнего запуска. Сверка после №808 пока не завершена. Испытания не моделировали зависание Guard.

**Таймер.** Сокращение заданной паузы на 3000 мс ускорило возврат ADB на 2977 мс. Это сильный косвенный признак исполнения Guard. На каждый вариант была одна попытка. [Расчёт](tools/guard_timing.py) вычитает две контрольные базы, 20 477 и 20 500 мс. Для №808 более раннее неопознанное событие USB даёт 3170 и 3147 мс вместо 3757 и 3734 мс. Все оценки ближе к маркеру 3250 мс, чем к 0 или 6500 мс.

**Экран.** В Android проверены 55 296 пикселей [рисунка G1](display/G1-preview.svg). Модель ARM64 в [Unicorn](https://www.unicorn-engine.org/) совпала с эталоном. На ранней стадии загрузки сигнал не подтверждён. Тайминги чтения двух возможных адресов и проверки 120 689 смещений согласуются с нулевыми значениями в выборке. Простое смещение логотипа при шаге строки 5120 байт маловероятно. Остаются возможны очистка через ClearScreen, другой формат поверхности или ограничение доступа гостя. Нужны данные о состоянии до и после ExitBootServices.

[10 публичных тестов и запуск на ПК](CONTRIBUTING.md) · 243 внутренних проверки (224 UB/CN и 19 CN-loader). Публичные тесты считаются отдельно.
