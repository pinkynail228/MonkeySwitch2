# Обновление стоковой Switch 2 с 22.x до 23.0.1 через Switch 1

[README](../../README.md) · [English](../en/firmware-update.md)

Этот маршрут использует **NX2 Local Updater AIO 1.0.1** и штатное **Match Version with Local Users**. Это не Civ-эксплойт: ESP32, N-Hole, Mac, kaiHEN на целевой консоли и интернет не требуются.

## 1. Статус проверки

| Вопрос | Что подтверждено |
|---|---|
| Что тестировал автор toolchain | Стоковая Switch 2: **22.5.0 → 23.0.1** через CFW Switch 1, полностью офлайн; также **21.0.1 → 23.0.1**. В обсуждении автор уточняет, что 22.5.0 был протестирован один раз |
| Проверены ли все версии 22.x | **Нет.** Отдельно задокументирована 22.5.0; для других 22.x нельзя обещать результат |
| Выполнялся ли этот update в рамках данного руководства | Нет; инструкция основана на upstream HOWTO и исходниках AIO 1.0.1 |
| Нужен ли ПК во время обновления | Нет |
| Нужна ли игра на Switch 1 | Нет |
| Нужна ли carrier-игра на Switch 2 | Да, на HOME; по умолчанию Mario Kart 8 Deluxe, поддерживается настройка Civ 7 |

Обновление прошивки может повредить консоль или данные. Не выключайте питание во время применения. Не используйте этот гайд для downgrade или повторного обновления уже обновлённой консоли.

## 2. Что потребуется

1. Стоковая Switch 2 на 22.x. «Stock» означает без CFW, а не необходимость делать factory reset.
2. Switch 1 с CFW, способная запускать homebrew из **Album**.
3. microSD Switch 1 с примерно **800 МБ** свободного места.
4. `nx2-local-updater.nro` из AIO 1.0.1.
5. Собственный `prod.keys`, полученный на этой Switch 1.
6. Распакованная папка прошивки Switch 2 **23.0.1** с `.cnmt`, `.cnmt.nca` и `.nca`.
7. Carrier-игра на Switch 2 с поддержкой *Match Version with Local Users*:
   - наиболее проверенный upstream-вариант для Switch 1 server: **Mario Kart 8 Deluxe**;
   - Civ 7 Switch 1 physical 1.0.0 можно указать в `config.ini`, но эта конкретная Switch 1 + Civ carrier комбинация отдельно не подтверждена в upstream HOWTO.

Для Switch 1 standalone **не нужны** ни дамп прошивки Switch 1, ни `PC_SERVER`, ни `SWITCH2_INSTALLER`.

## 3. Защита от выхода в интернет

До выключения авиарежима на Switch 2:

1. Откройте:

   ```text
   System Settings → Internet → Internet Settings
   ```

2. Удалите **все сохранённые Wi-Fi сети**. Консоль не должна иметь маршрут к Nintendo servers.
3. Не добавляйте домашнюю сеть, телефонную раздачу или N-Hole: они не участвуют в этом маршруте.
4. Зарядите обе консоли и расположите их рядом.

Если ранее update уже запускался/прерывался и появляется `2211-0525`, см. раздел ошибок ниже. Не делайте factory reset.

## 4. Подготовить microSD Switch 1

Структура:

```text
sdmc:/switch/nx2-local-updater/
  nx2-local-updater.nro
  prod.keys
  config.ini                  # необязательно; нужен для смены carrier
  firmwares/
    NX2_23_0_1/
      *.cnmt
      *.cnmt.nca
      *.nca
```

Правила:

- Скопируйте NRO из `SWITCH1_SERVER/SD_CARD/switch/nx2-local-updater/`.
- `prod.keys` должен лежать непосредственно в `/switch/nx2-local-updater/`.
- Прошивку нужно распаковать: один ZIP внутри `firmwares/` не заменяет папку с файлами.
- Если папка прошивки одна, она выбирается автоматически; при нескольких появится меню выбора.
- Не копируйте macOS-метаданные.
- Не публикуйте `prod.keys`, firmware или журналы с секретами.

### Проверка NRO

SHA-256 файла из AIO 1.0.1:

```text
660aa35ec66b7a3588d6526888584f251cbf6ff2c29055d1ca9c7153760127b1
```

На Mac:

```bash
shasum -a 256 /path/to/nx2-local-updater.nro
```

### Ключи Switch 1 на HOS 20+

Классический Lockpick_RCM может не содержать поколения ключей 13–16. Для Switch 1 HOS 20.0.0+ upstream требует актуальный дамп через Lockpick_RCM_PRO или Lockpick_RCM 1.9.20+. При `Missing key_area_key_*` остановитесь и обновите дамп ключей; не продолжайте с неполным файлом.

## 5. Carrier: выбрать один вариант

### Вариант A — Mario Kart 8 Deluxe, наиболее проверенный

`config.ini` не нужен. Значения по умолчанию:

```ini
carrier_title_id=0x0100152000022000
carrier_version=0x40000
carrier_display_version=4.0.1
nickname=NX2Updater
variation_id=12
group_id=8
auto_start=0
```

### Вариант B — Civilization VII Switch 1 physical 1.0.0

Создайте `/switch/nx2-local-updater/config.ini`:

```ini
carrier_title_id=0x0100C3601518C000
carrier_version=0
carrier_display_version=1.0.0
nickname=NX2Updater
variation_id=12
group_id=8
auto_start=0
```

Это поддерживаемая конфигурацией смена carrier, но не отдельно задокументированный end-to-end тест Switch 1 standalone. Не меняйте одновременно `variation_id`, `group_id` и другие параметры.

## 6. Обновление по шагам

> На Switch 1 открывайте NRO только через **Album → Homebrew Menu**. Не используйте R + game / Title Override: иначе `ldnCreateNetwork` может вернуть `0xc2cb`.

1. Убедитесь, что на Switch 2 удалены сохранённые Wi-Fi сети и **авиарежим выключен**.
2. На Switch 1 отключите сторонние sysmodules и ExeFS IPS patches; `ldn_mitm` не должен перехватывать LDN. Upstream проверял чистый запуск с нулём sysmodules и IPS.
3. Откройте на Switch 1:

   ```text
   Album → Homebrew Menu → NX2 Local Updater
   ```

   Ожидается `AppletType: 2` / Applet Mode.
4. Дождитесь проверки прошивки, обычно около 15 секунд:

   ```text
   Firmware VALIDATED: ... SHA-256 OK!
   ```

   Если проверки нет или она завершилась ошибкой, не продолжайте.
5. Нажмите **A — Stock Switch 2 Update**.
6. На Switch 2 выделите выбранную carrier-игру на HOME, затем:

   ```text
   + → Software Update → Match Version with Local Users → Join → NX2Updater
   ```

7. Дождитесь на Switch 1:

   ```text
   lcs: Lobby ready! Press [A] to trigger Switch 2 update
   ```

   Только после этого нажмите **A** на Switch 1.
8. Подтвердите обновление на Switch 2.
9. Не отменяйте процесс:
   - Phase 1: примерно 1 минута, индикатор может оставаться на 0 %;
   - Phase 2: обычно 4–6 минут передачи прошивки;
   - затем консоль перезагрузится.
10. После перезагрузки проверьте версию в System Settings. Ожидается **23.0.1**.
11. Не восстанавливайте сохранённые Wi-Fi сети и не подключайтесь к Nintendo services.

## 7. Ошибки

| Ошибка | Причина и действие |
|---|---|
| `0xc2cb` на Switch 1 | NRO запущен через Title Override. Перезапустите через Album/Applet Mode. |
| Группа `NX2Updater` не видна | Проверьте авиарежим OFF, близость консолей и точное соответствие carrier Title ID/version выбранной игре. Отключите LDN MITM/sysmodules. |
| `2211-0525` сразу после popup | Версия+exFAT уже совпадают либо остался stale SystemUpdateTask. Загрузите Switch 2 в Maintenance Mode, удерживая Vol+ и Vol− при включении, затем просто выключите без reset/wipe. |
| `Missing key_area_key_*` | Неполный/устаревший `prod.keys`; сделайте актуальный дамп на Switch 1. |
| `Incomplete / CORRUPTED firmware NCA` | Не хватает `.cnmt`/`.nca` или файл повреждён. Перекопируйте прошивку и дождитесь успешной SHA-256 проверки. |
| Ошибка до `Firmware VALIDATED` | Не переходите к Switch 2: сначала исправьте комплект файлов. |

Для ошибки, отличающейся от таблицы, сохраните точный код и последний этап. Не выключайте консоль во время активной передачи/применения.

## 8. После обновления

1. Убедитесь, что версия 23.0.1.
2. Только затем переходите к [установке Civ-Autoloader и kaiHEN](installation.md).
3. Не считайте поддержку exFAT доказанной только номером версии: проверьте `has_exfat` по [разделу хранения](storage-and-usb.md).
4. Безопасного downgrade в этом руководстве нет; не пытайтесь откатить систему через factory reset.

## Источники

- [NX2 Local Updater AIO 1.0.1 — авторская тема](https://gbatemp.net/threads/updating-a-switch-2-to-23-0-1-from-a-modded-switch-1.686892/)
- [Проверенный снимок AIO 1.0.1 и HOWTO](https://github.com/zeff9801/nx2-local-updater-macos/tree/0faac516ff588c30080610264f01e08a0e998e22)
- [Upstream provenance и SHA-256 исходного архива](https://github.com/zeff9801/nx2-local-updater-macos/blob/0faac516ff588c30080610264f01e08a0e998e22/UPSTREAM.md)
