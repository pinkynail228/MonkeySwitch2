# MonkeySwitch2

**[Русская версия](README.md)**

A practical guide to configuring your own Nintendo Switch 2 with Civ-Autoloader on ESP32-S3, kaiHEN, N Launcher, and nx2-flow. It also covers exFAT, USB file transfers, saves, mods, and translations.

> **Project status:** experimental toolchain. Compatibility with every game, freedom from bans/bricks, and data safety cannot be guaranteed. Make backups and change only one variable at a time.

## Start here

If the target Switch 2 is stock and still runs 22.x, first read [updating to 23.0.1 through a CFW Switch 1](docs/en/firmware-update.md). If the system is already on 23.0.1, skip that stage.

1. [Preparation, ESP32 flashing, and kaiHEN installation](docs/en/installation.md)
2. [exFAT and USB file transfers](docs/en/storage-and-usb.md)
3. [Launching games with N Launcher and nx2-flow](docs/en/games.md)
4. [Saves, mods, and translations](docs/en/saves-and-mods.md)
5. [Troubleshooting and recovery](docs/en/troubleshooting.md)

Reference sections:

- [Compatibility and host/donor behavior](docs/en/compatibility.md)
- [Pinned versions, SHA-256 hashes, and sources](docs/en/reference.md)

## Verified reference configuration

| Component | Verified version |
|---|---|
| Switch 2 | FW 23.0.1 |
| Entry point | Civ 7 for Switch 1, physical 1.0.0 |
| Board | ESP32-S3-DevKitC-1 N16R8 |
| Civ-Autoloader | 1.6.1 beta |
| kaiHEN | SeanHeuc 20261208.1 |
| N Launcher | 0.0.45 |
| nx2-flow | 0.8.2 |
| NS2xUSBDirect | 0.6.1-RC1 |

Verified: persistent save installation, kaiHEN and hbmenu launch, exFAT detection, large NUP transfers over USB, and **ELDEN RING Tarnished Edition 1.0.1 via N Launcher Direct Loader + Hogwarts Legacy SW2 Edition**.

Important: exFAT support was **already present** on the reference console. The exFAT installer was not used. Do not run that stage blindly on another system.

## Quick route

```text
Your own keys + FAT32 microSD
        ↓
Civ-Autoloader on ESP32-S3 → open N-Hole Wi-Fi network
        ↓
Optionally connect Switch 2 to N-Hole → Civ 7: Wireless Lobby
        ↓
Tap BOOT once → install XSTRIG.Civ7Save
        ↓
Civ 7 → Load Game → kaiHEN → hbmenu by holding R
        ↓
NS2xUSBDirect → /nx2-flow/games/
        ↓
N Launcher → Direct Loader → Automatic memory
```

`N-Hole` is the ESP32's open Wi-Fi access point in idle mode, not a Civ 7 game room. The Switch 2 can join it for the offline connectivity check; the Mac does not need to join. BOOT is tapped briefly and only for save installation. Subsequent `Load Game` launches are offline and do not wait for a network or another BOOT installation. See [N-Hole and installation](docs/en/installation.md#4-what-n-hole-is-and-how-to-use-it).

The ESP32 is not physically connected to the Switch 2. Internet access is unnecessary, but airplane mode must be off. Installing `XSTRIG.Civ7Save` **replaces every Civ 7 single-player save**; back them up and do not choose `Load Game` in the same game session after writing.

## Safety rules

- Before running the Civ exploit, read the official [brick-risk documentation](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md). Do not close the game or reboot while the exploit is running; the required actions for `SAFE`, `UNSAFE`, and `UNKNOWN` states differ.
- Never publish `prod.keys`, key values, `keys.bin`, personal paths, or secret dumps.
- Do not add links to pirated packages, keys, or illegal content sources.
- Do not flash the ESP32, format the microSD, or update working components without a reason.
- Do not install unsigned system titles or HOME forwarders for convenience.
- Keep `.DS_Store`, `._*`, `.Spotlight-V100`, `.Trashes`, `.fseventsd`, and `__MACOSX` off the microSD.
- Do not download a large game back to the computer merely to hash it: verify its exact remote path and size after USB transfer.

## License and legal notices

MonkeySwitch2's original documentation and helper scripts are distributed under the [MIT License](LICENSE). Third-party programs referenced by the guide retain their own licenses.

The project is not affiliated with Nintendo. Trademarks belong to their respective owners; the repository contains no keys, firmware, games, piracy links, or branded graphical assets. See [NOTICE.md](NOTICE.md) for details.

The license and disclaimer do not eliminate rightsholder requests or user responsibility. Contribution rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## For agents and contributors

See [AGENTS.md](AGENTS.md) for documentation rules. Russian and English versions must be updated together; verified observations must not be turned into compatibility guarantees.

For test results, use **Issues → New issue → Compatibility report / Отчёт о совместимости**. The form records menu launch, gameplay, saving, reloading, and donor restoration separately.
