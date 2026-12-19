# MonkeySwitch2

**[English version](README.en.md)**

Практическое руководство по настройке личной Nintendo Switch 2 с Civ-Autoloader на ESP32-S3, kaiHEN, N Launcher и nx2-flow. Отдельно описаны exFAT, перенос файлов по USB, сохранения, моды и переводы.

> **Статус проекта:** экспериментальный toolchain. Нельзя гарантировать совместимость каждой игры, отсутствие бана/брика или сохранность данных. Делайте резервные копии и меняйте только один параметр за раз.

## С чего начать

1. [Подготовка, прошивка ESP32 и установка kaiHEN](docs/ru/installation.md)
2. [exFAT и перенос файлов по USB](docs/ru/storage-and-usb.md)
3. [Запуск игр через N Launcher и nx2-flow](docs/ru/games.md)
4. [Сохранения, моды и переводы](docs/ru/saves-and-mods.md)
5. [Диагностика и восстановление](docs/ru/troubleshooting.md)

Справочные разделы:

- [Совместимость и host/donor](docs/ru/compatibility.md)
- [Закреплённые версии, SHA-256 и источники](docs/ru/reference.md)

## Проверенная эталонная конфигурация

| Компонент | Проверенная версия |
|---|---|
| Switch 2 | FW 23.0.1 |
| Entry point | Civ 7 для Switch 1, physical 1.0.0 |
| Плата | ESP32-S3-DevKitC-1 N16R8 |
| Civ-Autoloader | 1.6.1 beta |
| kaiHEN | SeanHeuc 20261208.1 |
| N Launcher | 0.0.45 |
| nx2-flow | 0.8.2 |
| NS2xUSBDirect | 0.6.1-RC1 |

Проверено: установка persistent save, запуск kaiHEN и hbmenu, чтение exFAT, перенос больших NUP по USB и запуск **ELDEN RING Tarnished Edition 1.0.1 через N Launcher Direct Loader + Hogwarts Legacy SW2 Edition**.

Важно: на эталонной консоли поддержка exFAT **уже присутствовала**. Установщик exFAT не применялся. Не выполняйте этот этап вслепую на другой системе.

## Краткий маршрут

```text
Собственные ключи + FAT32 microSD
        ↓
Civ-Autoloader на ESP32-S3
        ↓
Civ 7: Wireless Lobby → BOOT → XSTRIG.Civ7Save
        ↓
kaiHEN → hbmenu через удержание R
        ↓
NS2xUSBDirect → /nx2-flow/games/
        ↓
N Launcher → Direct Loader → Automatic memory
```

ESP32 не подключается к Switch 2 физически: плата нужна для локального канала `N-Hole`. Mac к `N-Hole` подключать не требуется. Интернет не нужен, но авиарежим на консоли должен быть выключен для локальной беспроводной игры Civ 7.

## Правила безопасности

- Не публикуйте `prod.keys`, значения ключей, `keys.bin`, личные пути или дампы секретов.
- Не добавляйте ссылки на пиратские сборки, ключи или источники нелегального контента.
- Не прошивайте ESP32, не форматируйте microSD и не обновляйте рабочие компоненты без необходимости.
- Не устанавливайте неподписанные системные тайтлы и HOME-forwarders ради удобства.
- Не копируйте на microSD `.DS_Store`, `._*`, `.Spotlight-V100`, `.Trashes`, `.fseventsd` и `__MACOSX`.
- Не скачивайте большую игру обратно на компьютер только ради хеша: после USB-переноса проверьте точный путь и размер.

## Для агентов и контрибьюторов

Правила изменения документации находятся в [AGENTS.md](AGENTS.md). Русская и английская версии должны изменяться синхронно; факты о проверке нельзя превращать в гарантии совместимости.
