# MonkeySwitch2

**[English version](README.en.md)**

Практическое руководство по настройке личной Nintendo Switch 2 с Civ-Autoloader на ESP32-S3, kaiHEN, N Launcher и nx2-flow. Отдельно описаны exFAT, перенос файлов по USB, сохранения, моды и переводы.

> **Статус проекта:** экспериментальный toolchain. Нельзя гарантировать совместимость каждой игры, отсутствие бана/брика или сохранность данных. Делайте резервные копии и меняйте только один параметр за раз.

## Частые вопросы

<details>
<summary><strong>Нужен ли интернет или подключение к серверам Nintendo?</strong></summary>

Нет. Не подключайте консоль к Nintendo services и не восстанавливайте доступ в интернет ради обновления или запуска. Перед обновлением стоковой Switch 2 удалите все сохранённые Wi-Fi сети. `N-Hole` не имеет выхода в интернет и не пересылает трафик наружу.

</details>

<details>
<summary><strong>Что делать после полного выключения консоли?</strong></summary>

Stage 2 выполняется заново один раз после полного power cycle:

1. Вставьте microSD и включите консоль.
2. Запустите Civ 7.
3. Выберите **Load Game → `XSTRIG.Civ7Save`**.
4. Дождитесь `kaiHEN booted` / `Autoloader finished` и зелёных 100 %.
5. Полностью закройте Civ 7.
6. Зажмите **R** над подходящей игрой и держите до открытия hbmenu.

BOOT, ESP32 и перепрошивка для этого не нужны. Если меню Civ 7 тормозит без connectivity check, включите ESP32, подключите консоль к `N-Hole`, но не нажимайте BOOT. Подробности: [последующие запуски](docs/ru/installation.md#последующие-запуски).

</details>

<details>
<summary><strong>Нужно ли повторять это после обычного сна?</strong></summary>

Обычный sleep не является полным выключением. Не перезапускайте autoloader без необходимости. Stage 2 нужен после полного выключения/power cycle или если сессия kaiHEN иначе была потеряна.

</details>

<details>
<summary><strong>Что такое N-Hole и нужно ли подключать к нему Mac?</strong></summary>

`N-Hole` — открытая Wi-Fi точка ESP32 в idle-режиме, а не комната Civ 7. Она помогает консоли пройти connectivity check без интернета. При использовании этого режима к `N-Hole` подключается Switch 2; Mac подключать не обязательно. Во время установки плата покидает N-Hole, а после возврата в idle консоль можно подключить снова. См. [N-Hole](docs/ru/installation.md#4-n-hole-что-это-и-как-с-ним-работать).

</details>

<details>
<summary><strong>Нужно ли каждый раз нажимать BOOT или прошивать ESP32?</strong></summary>

Нет. Короткий BOOT нужен только для первичной записи autoloader save. При обычном `Load Game` его не нажимайте. Полная прошивка нужна только для восстановления или осознанной смены прошивки; full erase потребует заново выполнить BOOT-установку сохранения.

</details>

<details>
<summary><strong>Затрагиваются ли сохранения?</strong></summary>

Да: установка `XSTRIG.Civ7Save` **заменяет все одиночные сохранения Civ 7**. Сделайте резервную копию заранее. Сохранения игр через N Launcher Direct Loader находятся отдельно в `/switch/n-launcher/<title-id>/save/`; это не Nintendo Cloud и не автоматическая синхронизация с другой консолью.

</details>

<details>
<summary><strong>Как открыть hbmenu и что такое host?</strong></summary>

После завершения autoloader закройте Civ 7, зажмите **R** перед запуском выбранной игры и держите до hbmenu. Если открылась сама игра, повторите. Первый запуск иногда захватывает только policy. Для N Launcher Direct Loader игра, над которой открыт hbmenu, становится host и влияет на память и сервисы.

</details>

<details>
<summary><strong>Куда копировать игры и как обновить список?</strong></summary>

Используйте NS2xUSBDirect по USB и общую папку `/nx2-flow/games/`. В N Launcher выберите **− → Folder**, укажите эту папку и при необходимости нажмите **X → Refresh**. После большого переноса проверьте точный путь и размер, не скачивая файл обратно только ради хеша. См. [USB-перенос](docs/ru/storage-and-usb.md).

</details>

<details>
<summary><strong>Какой loader выбрать для Switch 2 и Switch 1?</strong></summary>

Для нативных Switch 2 NUP начните с **N Launcher → Direct Loader → Automatic memory**. Для Switch 1 NSP/XCI/NSZ и `01...` NUP используется **LayeredFS + совместимый Switch 1 donor**. После Switch 1 LayeredFS обязательно повторно откройте N Launcher до запуска donor. Для crash в nx2-flow существует [отдельная процедура](docs/ru/troubleshooting.md#nx2-flow-layeredfs-crash-или-чёрный-экран).

</details>

<details>
<summary><strong>Можно ли установить Civ-Autoloader на стоковую 22.x?</strong></summary>

Целевая консоль должна быть на **23.0.1**. Для стоковой 22.x используйте отдельный [гайд обновления через прошитую Switch 1](docs/ru/firmware-update.md). Upstream подтверждает 22.5.0 → 23.0.1, а не каждую версию 22.x. Само обновление не требует ESP32 или интернета.

</details>

<details>
<summary><strong>Это безопасно и исключает бан/брик?</strong></summary>

Нет такой гарантии. Не закрывайте игру и не перезагружайте консоль во время exploit. Действия при `STATE IS SAFE TO RESTART`, `STATE IS UNSAFE` и `STATE IS UNKNOWN` различаются; заранее прочитайте официальный [BRICK_RISKS.md](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md). Не обновляйте рабочие компоненты без отдельной проверки и плана отката.

</details>

## С чего начать

Если целевая Switch 2 ещё стоковая и работает на 22.x, сначала откройте [обновление до 23.0.1 через прошитую Switch 1](docs/ru/firmware-update.md). Если система уже 23.0.1, этот этап пропустите.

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
Civ-Autoloader на ESP32-S3 → открытая Wi-Fi сеть N-Hole
        ↓
При необходимости подключить Switch 2 к N-Hole → Civ 7: Wireless Lobby
        ↓
Коротко нажать BOOT один раз → установить XSTRIG.Civ7Save
        ↓
Civ 7 → Load Game → kaiHEN → hbmenu через удержание R
        ↓
NS2xUSBDirect → /nx2-flow/games/
        ↓
N Launcher → Direct Loader → Automatic memory
```

`N-Hole` — открытая Wi-Fi точка ESP32 в idle-режиме, а не игровая комната Civ 7. Для offline connectivity check к ней может подключаться Switch 2; Mac подключать не обязательно. BOOT нажимается коротко и только для установки сохранения. Последующий `Load Game` работает офлайн и не ждёт сеть; повторная BOOT-установка не нужна. Подробности: [N-Hole и установка](docs/ru/installation.md#4-n-hole-что-это-и-как-с-ним-работать).

ESP32 не подключается к Switch 2 физически. Интернет не нужен, но авиарежим на консоли должен быть выключен. Установка `XSTRIG.Civ7Save` **заменяет все одиночные сохранения Civ 7**; сделайте копию и не выбирайте `Load Game` в той же игровой сессии после записи.

## Правила безопасности

- До запуска Civ-эксплойта прочитайте официальное [описание рисков повреждения консоли](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md). Не закрывайте игру и не перезагружайте консоль во время работы exploit; действия при `SAFE`, `UNSAFE` и `UNKNOWN` различаются.
- Не публикуйте `prod.keys`, значения ключей, `keys.bin`, личные пути или дампы секретов.
- Не добавляйте ссылки на пиратские сборки, ключи или источники нелегального контента.
- Не прошивайте ESP32, не форматируйте microSD и не обновляйте рабочие компоненты без необходимости.
- Не устанавливайте неподписанные системные тайтлы и HOME-forwarders ради удобства.
- Не копируйте на microSD `.DS_Store`, `._*`, `.Spotlight-V100`, `.Trashes`, `.fseventsd` и `__MACOSX`.
- Не скачивайте большую игру обратно на компьютер только ради хеша: после USB-переноса проверьте точный путь и размер.

## Лицензия и правовые уведомления

Оригинальная документация и вспомогательные скрипты MonkeySwitch2 распространяются по [MIT License](LICENSE). Сторонние программы, упомянутые в руководстве, используют собственные лицензии.

Проект не аффилирован с Nintendo. Товарные знаки принадлежат их правообладателям; репозиторий не содержит ключей, firmware, игр, пиратских ссылок и фирменных графических материалов. Подробности: [NOTICE.md](NOTICE.md).

Лицензия и дисклеймер не исключают требований правообладателей или ответственности пользователя. Правила пополнения репозитория: [CONTRIBUTING.md](CONTRIBUTING.md).

## Для агентов и контрибьюторов

Правила изменения документации находятся в [AGENTS.md](AGENTS.md). Русская и английская версии должны изменяться синхронно; факты о проверке нельзя превращать в гарантии совместимости.

Для результата теста используйте **Issues → New issue → Compatibility report / Отчёт о совместимости**. Форма отдельно фиксирует запуск меню, gameplay, сохранение, повторную загрузку и восстановление donor.
