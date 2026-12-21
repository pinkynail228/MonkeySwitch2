# MonkeySwitch2

**[English version](README.en.md)**

Практическое руководство по настройке личной Nintendo Switch 2 с Civ-Autoloader на ESP32-S3, kaiHEN, N Launcher и nx2-flow. Отдельно описаны exFAT, перенос файлов по USB, сохранения, моды и переводы.

> **Статус проекта:** экспериментальный toolchain. Нельзя гарантировать совместимость каждой игры, отсутствие бана/брика или сохранность данных. Делайте резервные копии и меняйте только один параметр за раз.

## С чего начать

Если целевая Switch 2 ещё стоковая и работает на 22.x, сначала откройте [офлайн-обновление до 23.0.1 через Civilization VII](docs/ru/firmware-update.md) (без второй консоли через Linux + USB Wi-Fi адаптер либо через прошитую Switch 1; раздел описан по upstream и не тестировался автором). Если система уже на 23.0.1, этот этап пропустите.

1. [Подготовка, прошивка ESP32 и установка kaiHEN](docs/ru/installation.md)
2. [exFAT и перенос файлов по USB](docs/ru/storage-and-usb.md)
3. [Выбор игр-доноров (host/donor), системные ресурсы и совместимость](docs/ru/compatibility.md)
4. [Запуск игр через N Launcher и nx2-flow](docs/ru/games.md)
5. [Сохранения, моды и переводы](docs/ru/saves-and-mods.md)
6. [Диагностика и восстановление](docs/ru/troubleshooting.md)

Справочные разделы и быстрые ответы:

- [Закреплённые версии, SHA-256 и источники](docs/ru/reference.md)
- [Частые вопросы (интернет, сон vs выключение, доноры, N-Hole, BOOT)](#частые-вопросы)

## Краткий маршрут

```text
Stage 1 — первичная установка сохранения (один раз):
  Собственные ключи + FAT32 microSD Express (только Express!)
          ↓
  Civ-Autoloader на ESP32-S3 (порт USB) → открытая Wi-Fi сеть N-Hole
          ↓
  При необходимости подключить Switch 2 к N-Hole → Civ 7: Wireless Lobby
          ↓
  Коротко нажать BOOT один раз (~50 мс) → установить XSTRIG.Civ7Save и закрыть Civ 7

Stage 2 — запуск после каждого полного выключения (офлайн, без ESP32 и BOOT):
  Civ 7 → Load Game → XSTRIG.Civ7Save → kaiHEN → закрыть Civ 7 → hbmenu через удержание R
          ↓
  NS2xUSBDirect (libmtp) → /nx2-flow/games/
          ↓
  N Launcher (при первом старте: L → English) → Direct Loader → Automatic memory
```

- `N-Hole` — открытая Wi-Fi точка ESP32 в idle-режиме, а не игровая комната Civ 7. Для offline connectivity check к ней подключается сама Switch 2; Mac подключать не обязательно. Подробности: [N-Hole и установка](docs/ru/installation.md#4-n-hole-что-это-и-как-с-ним-работать).
- ESP32 не подключается к Switch 2 физически. Интернет не нужен, но авиарежим на консоли должен быть выключен.
- Установка `XSTRIG.Civ7Save` **заменяет все одиночные сохранения Civ 7 у выбранного профиля консоли**. Чтобы не трогать сохранения основного аккаунта, используйте для Civ 7 отдельный локальный профиль пользователя на Switch 2 и не выбирайте `Load Game` в той же игровой сессии сразу после записи.

## Проверенная эталонная конфигурация

| Компонент | Проверенная версия |
|---|---|
| Switch 2 | FW 23.0.1 |
| Entry point | Civ 7 для Switch 1, physical 1.0.0 |
| Плата | ESP32-S3-DevKitC-1 N16R8 |
| Карта памяти | Только microSD Express |
| Civ-Autoloader | 1.6.1 beta |
| kaiHEN | SeanHeuc 20261208.1 |
| N Launcher | 0.0.45 |
| nx2-flow | 0.8.2 |
| NS2xUSBDirect | 0.6.1-RC1 |

Проверено: установка persistent save, запуск kaiHEN и hbmenu, чтение exFAT, перенос больших NUP по USB и запуск **ELDEN RING Tarnished Edition 1.0.1 через N Launcher Direct Loader + Hogwarts Legacy SW2 Edition**.

Важно: на эталонной консоли поддержка exFAT **уже присутствовала**. Режим установки в `nx2-exfat-installer` не применялся. Не выполняйте активацию exFAT вслепую на другой системе.

## Правила безопасности

- До запуска Civ-эксплойта прочитайте официальное [описание рисков повреждения консоли](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md). Не закрывайте игру и не перезагружайте консоль во время работы exploit; действия при `SAFE`, `UNSAFE` и `UNKNOWN` различаются.
- Используйте на Switch 2 **только карты microSD Express**. Не вставляйте и не используйте обычные (UHS-I / не-Express) карты microSD: они часто становятся причиной брика консоли.
- Не публикуйте `prod.keys`, значения ключей, `keys.bin`, личные пути или дампы секретов.
- Не добавляйте ссылки на пиратские сборки, ключи или источники нелегального контента.
- Не прошивайте ESP32, не форматируйте microSD и не обновляйте рабочие компоненты без необходимости.
- Не устанавливайте неподписанные системные тайтлы и HOME-forwarders ради удобства.
- Не копируйте на microSD `.DS_Store`, `._*`, `.Spotlight-V100`, `.Trashes`, `.fseventsd` и `__MACOSX`.
- Не скачивайте большую игру обратно на компьютер только ради хеша: после USB-переноса проверьте точный путь и размер.

## Частые вопросы

<details>
<summary><strong>Нужен ли интернет или подключение к серверам Nintendo?</strong></summary>

Нет. Не подключайте консоль к Nintendo services и не восстанавливайте доступ в интернет ради обновления или запуска. Перед обновлением стоковой Switch 2 удалите все сохранённые Wi-Fi сети. `N-Hole` не имеет выхода в интернет и не пересылает трафик наружу.

</details>

<details>
<summary><strong>Что делать после полного выключения консоли?</strong></summary>

Stage 2 выполняется заново один раз после полного power cycle:

1. Вставьте microSD Express и включите консоль.
2. Запустите Civ 7 под профилем, куда установлен autoloader save.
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

Нет. Короткий BOOT нужен только для первичной записи `XSTRIG.Civ7Save` (Stage 1). При обычном `Load Game` (Stage 2) его не нажимайте. Само сохранение хранится на консоли и не исчезает при перепрошивке ESP32; повторять BOOT-установку нужно только если вы обновили версию Civ-Autoloader на плате и хотите перезаписать payload сохранения на самой Switch 2.

</details>

<details>
<summary><strong>Как открыть hbmenu и что такое host?</strong></summary>

После завершения autoloader закройте Civ 7, зажмите **R** перед запуском выбранной игры и держите до hbmenu. Если вместо hbmenu открылась обычная игра (при первом старте тайтла kaiHEN может только считать его `NPDM`/policy), закройте её и повторите запуск с удержанием **R**. Для N Launcher Direct Loader игра, над которой открыт hbmenu, становится host и задаёт бюджет памяти и доступные сервисы.

</details>

<details>
<summary><strong>Куда копировать игры и как обновить список?</strong></summary>

Используйте NS2xUSBDirect по USB и папку `/nx2-flow/games/`. При первом открытии N Launcher переключите язык интерфейса с португальского на английский (**L → Idioma do menu / Language → English**) и там же отключите автопроверку обновлений, затем выберите **− → Folder**, укажите `/nx2-flow/games/` и при необходимости нажмите **X → Refresh**. Если тестируете тот же `.nup` в nx2-flow, учтите, что в режиме LayeredFS по умолчанию nx2-flow распаковывает пакет и удаляет исходный `.nup`. См. [USB-перенос](docs/ru/storage-and-usb.md) и [запуск игр](docs/ru/games.md).

</details>

<details>
<summary><strong>Какой loader выбрать для Switch 2 и Switch 1?</strong></summary>

Для нативных Switch 2 NUP начните с **N Launcher → Direct Loader → Automatic memory**. Для Switch 1 NSP/XCI/NSZ и `01...` NUP используется **LayeredFS + совместимый Switch 1 donor**. После Switch 1 LayeredFS обязательно повторно откройте N Launcher до запуска donor. Для crash в nx2-flow существует [отдельная процедура](docs/ru/troubleshooting.md#nx2-flow-layeredfs-crash-или-чёрный-экран).

</details>

<details>
<summary><strong>Какой картридж купить в качестве донора для игр Switch 2 и Switch 1?</strong></summary>

Под нативные игры Switch 2 (`0400...`) и игры первой Switch (`0100...`) нужны **разные** картриджи. Для офлайн-Switch 2 берите только полноценный картридж с данными на носителе (**не `Game-Key Card`**): лучший универсальный хост Switch 2 — **Mario Kart World** (`192 / 64 МБ`), альтернатива — **Cyberpunk 2077: Ultimate Edition** (`128 / 64 МБ`); не покупайте в офлайн пустые `Game-Key Card` (*FF7 Rebirth*, *Hogwarts Legacy SW2*, *Split Fiction*) и слабый по ресурсам *DK Bananza* (`48 / 0 МБ`). Для игр первой Switch нужен чистый 64-битный картридж Switch 1 без `Switch 2 Edition` (например, **Pokémon Legends: Arceus** с `16 МБ SysRes` или **Zelda: Breath of the Wild** без S2E-апгрейда); **`Pokémon Legends: Z-A`** и **`Pokémon HOME`** жёстко заблокированы в коде N Launcher, а входной картридж *Civ 7* лучше не использовать как донора. Таблицы: [выбор доноров и совместимость](docs/ru/compatibility.md).

</details>

<details>
<summary><strong>Можно ли установить Civ-Autoloader на стоковую 22.x?</strong></summary>

Целевая консоль должна быть на **23.0.1**. Для стоковой 22.x используйте отдельный [гайд офлайн-обновления до 23.0.1 через Civilization VII](docs/ru/firmware-update.md): в нём разобраны маршрут без второй консоли (через Linux / Live USB / VM с совместимым USB Wi-Fi адаптером) и маршрут через прошитую Switch 1. Этот раздел составлен по upstream (`NX2 Local Updater AIO 1.0.1`) и **не тестировался автором гайда**; upstream подтверждает 22.5.0 → 23.0.1, а не каждую версию 22.x.

</details>

<details>
<summary><strong>Это безопасно и исключает бан/брик?</strong></summary>

Нет такой гарантии. Не закрывайте игру и не перезагружайте консоль во время exploit. Действия при `STATE IS SAFE TO RESTART`, `STATE IS UNSAFE` и `STATE IS UNKNOWN` различаются; заранее прочитайте официальный [BRICK_RISKS.md](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md). Не обновляйте рабочие компоненты без отдельной проверки и плана отката.

</details>

## Лицензия и правовые уведомления

Оригинальная документация и вспомогательные скрипты MonkeySwitch2 распространяются по [MIT License](LICENSE). Сторонние программы, упомянутые в руководстве, используют собственные лицензии.

Проект не аффилирован с Nintendo. Товарные знаки принадлежат их правообладателям; репозиторий не содержит ключей, firmware, игр, пиратских ссылок и фирменных графических материалов. Подробности: [NOTICE.md](NOTICE.md).

Лицензия и дисклеймер не исключают требований правообладателей или ответственности пользователя. Правила пополнения репозитория: [CONTRIBUTING.md](CONTRIBUTING.md).

## Для агентов и контрибьюторов

Правила изменения документации находятся в [AGENTS.md](AGENTS.md). Русская и английская версии должны изменяться синхронно; факты о проверке нельзя превращать в гарантии совместимости.

Для результата теста используйте **Issues → New issue → Compatibility report / Отчёт о совместимости**. Форма отдельно фиксирует запуск меню, gameplay, сохранение, повторную загрузку и восстановление donor.
