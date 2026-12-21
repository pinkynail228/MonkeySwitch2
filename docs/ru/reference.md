# Закреплённые версии, SHA-256 и источники

[README](../../README.md) · [English](../en/reference.md)

## 1. Эталонный стек

| Компонент | Версия |
|---|---|
| Switch 2 | FW 23.0.1 |
| Civ 7 entry point | Switch 1 physical 1.0.0 |
| ESP32 | ESP32-S3-DevKitC-1 N16R8 |
| Civ-Autoloader | 1.6.1 beta |
| kaiHEN | SeanHeuc 20261208.1 |
| N Launcher | 0.0.45 |
| nx2-flow | 0.8.2 |
| NS2xUSBDirect | 0.6.1-RC1 |
| NX2 Local Updater AIO | 1.0.1, снимок `0faac516` |

Не подменяйте версии более новыми без отдельной проверки. Civ-Autoloader 1.7.0 beta не входил в проверенный стек.

## 2. SHA-256 архивов

| Файл | SHA-256 |
|---|---|
| `Civ-Autoloader-esp32-1.6.1-beta.zip` | `73a52c688be10c472d372c312f06ff3c22ce318547fa9cd15e4a4ef83cfb6d3b` |
| `kaiHEN-20261208.1.zip` | `7c06c290fd7afda07fcddee1cae7f8ee26493d44a4071608ef05308ddf128e6e` |
| `N-Launcher-v0.0.45-Switch2.zip` | `a5a5e6047f77e067d069864d0cb5a6a8fc4c4b5c786bc1d466276949600a1dfd` |
| `nx2-flow-0.8.2.zip` | `a4aaf22cb39255985e237ff53f1102fe5c4ae7ef431c86714be977db103b5caa` |
| `NS2xUSBDirect-v0.6.1-RC1.zip` | `9d4d4654f7bb7f90952383c7e731974be0ed56d05078a01da2c2a68223d11507` |
| `Ounce-Firmware.23.0.1.zip` | `7bb3b95f4cecd3f6d0d2f9242bc7c0c8a0dc9af6b6c92023d2c26b0f31f644cd` |
| `nx2-exfat-installer.nro` | `c20dc0ed6c2764213426d1900f3c3b6707090d06727ea054c07bffc64c8ce5d9` |

Проверка на macOS:

```bash
shasum -a 256 "/path/to/package.zip"
```

Хеш подтверждает целостность конкретного файла, но не гарантирует безопасность или совместимость с другой системой.

## 3. SHA-256 отдельных установленных файлов

| Файл | SHA-256 |
|---|---|
| `switch/n-launcher/n-launcher.nro` | `0c02dbd0945dfe1ab8df57437f77d0d6aafcec5c41ff4cf212ec480e11ec0f1c` |
| `switch/nx2-flow/nx2-flow.nro` | `5c27817ff75a4019ba64ad1039eb6881b06342954f226630b3b4eded17e8b04e` |
| `switch/nx2-flow/nx2-game.nro` | `11dfff47a88b294de61affcf25614b49674c717f4c1bf728cea0317761ae40b5` |
| `nx2-flow/standin.nso` | `006660786f9a2a27a4bc0038049f48844237069772047710cbb9e3d14c11139f` |
| `switch/NS2xUSBDirect/NS2xUSBDirect.nro` | `dc33878922d37da8b74edd77e7710060f05a8dab299209e8d0c9f05a62330f2d` |
| Switch 1: `switch/nx2-local-updater/nx2-local-updater.nro` | `660aa35ec66b7a3588d6526888584f251cbf6ff2c29055d1ca9c7153760127b1` |

## 4. Официальные источники

- [Civ-Autoloader](https://github.com/SeanHeuc/Civ-Autoloader)
- [Civ-Autoloader: официальные риски и состояния безопасности](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md)
- [Civ-Autoloader 1.6.1: flashing and first run](https://github.com/SeanHeuc/Civ-Autoloader/blob/v1.6.1-beta/docs/flashing.md)
- [kaiHEN 20261208.1](https://github.com/SeanHeuc/kaihen/releases/tag/20261208.1)
- [N Launcher 0.0.45](https://github.com/davidkalil10/n-launcher/releases/tag/v0.0.45)
- [N Launcher architecture and compatibility](https://github.com/davidkalil10/n-launcher/tree/v0.0.45/docs)
- [nx2-flow 0.8.2](https://github.com/Olmectron/nx2-flow/releases/tag/v0.8.2)
- [Ounce Firmware 23.0.1](https://github.com/THZoria/Ounce_Firmware/releases/tag/23.0.1)
- [NX2 Local Updater AIO 1.0.1 — закреплённый снимок](https://github.com/zeff9801/nx2-local-updater-macos/tree/0faac516ff588c30080610264f01e08a0e998e22)
- [NX2 Local Updater AIO — авторская тема](https://gbatemp.net/threads/updating-a-switch-2-to-23-0-1-from-a-modded-switch-1.686892/)
- [SwitchBrew NPDM](https://switchbrew.org/wiki/NPDM)
- [SwitchBrew NCA](https://switchbrew.org/wiki/NCA)

Примечание по `NS2xUSBDirect 0.6.1-RC1`: это отдельный standalone prerelease-пакет MTP-переноса для Switch 2 (распространяется отдельно от `NS2xZilla`); сверяйте используемый архив и `NS2xUSBDirect.nro` строго по закреплённым SHA-256 из разделов 2 и 3.

## 5. Границы проверки

### Проверено на эталонной конфигурации

- прошивка ESP32-S3 и установка persistent save;
- запуск kaiHEN через `XSTRIG.Civ7Save`;
- hbmenu через R;
- чтение exFAT-карты;
- USB-перенос больших NUP через NS2xUSBDirect/libmtp;
- ELDEN RING через N Launcher Direct Loader + Hogwarts;
- gameplay ELDEN RING.

### Не проверено как общая процедура

- установка exFAT на систему, где поддержка изначально отсутствует;
- локальное выполнение офлайн-обновления 22.x → 23.0.1 через Civilization VII (маршруты через Linux `PC_SERVER`, прошитую Switch 1 и сторонние ESP32-S3 обёртки не тестировались автором руководства; подтверждение 22.5.0 → 23.0.1 относится к upstream);
- запуск всех перечисленных игр и всех host-комбинаций;
- любые более новые версии компонентов;
- все Switch 1 updates, DLC и donors;
- конкретные моды и переводы;
- автоматическая синхронизация сохранений;
- отсутствие бана, брика или потери данных.

[Вернуться к README](../../README.md).
