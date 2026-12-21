# MonkeySwitch2

**[Русская версия](README.md)**

A practical guide to configuring your own Nintendo Switch 2 with Civ-Autoloader on ESP32-S3, kaiHEN, N Launcher, and nx2-flow. It also covers exFAT, USB file transfers, saves, mods, and translations.

> **Project status:** experimental toolchain. Compatibility with every game, freedom from bans/bricks, and data safety cannot be guaranteed. Make backups and change only one variable at a time.

## Start here

If the target Switch 2 is stock and still runs 22.x, first read [offline updating to 23.0.1 via Civilization VII](docs/en/firmware-update.md) (either without a second console via Linux + a USB Wi-Fi adapter or via a CFW Switch 1; documented from upstream and not tested by the author). If the system is already on 23.0.1, skip that stage.

1. [Preparation, ESP32 flashing, and kaiHEN installation](docs/en/installation.md)
2. [exFAT and USB file transfers](docs/en/storage-and-usb.md)
3. [Choosing host/donor games, system resources, and compatibility](docs/en/compatibility.md)
4. [Launching games with N Launcher and nx2-flow](docs/en/games.md)
5. [Saves, mods, and translations](docs/en/saves-and-mods.md)
6. [Troubleshooting and recovery](docs/en/troubleshooting.md)

Reference sections and quick answers:

- [Pinned versions, SHA-256 hashes, and sources](docs/en/reference.md)
- [Frequently asked questions (internet, sleep vs power-off, donors, N-Hole, BOOT)](#frequently-asked-questions)

## Quick route

```text
Stage 1 — initial save installation (one time):
  Your own keys + FAT32 microSD (microSD Express recommended)
          ↓
  Civ-Autoloader on ESP32-S3 (USB port) → open N-Hole Wi-Fi network
          ↓
  Optionally connect Switch 2 to N-Hole → Civ 7: Wireless Lobby
          ↓
  Tap BOOT once (~50 ms) → install XSTRIG.Civ7Save and close Civ 7

Stage 2 — launch after each full power-off (offline, no ESP32 or BOOT):
  Civ 7 → Load Game → XSTRIG.Civ7Save → kaiHEN → close Civ 7 → hbmenu by holding R
          ↓
  NS2xUSBDirect (libmtp) → /nx2-flow/games/
          ↓
  N Launcher (on first launch: L → English) → Direct Loader → Automatic memory
```

- `N-Hole` is the ESP32's open Wi-Fi access point in idle mode, not a Civ 7 game room. The Switch 2 itself joins it for the offline connectivity check; the Mac does not need to join. See [N-Hole and installation](docs/en/installation.md#4-what-n-hole-is-and-how-to-use-it).
- The ESP32 is not physically connected to the Switch 2. Internet access is unnecessary, but airplane mode must be off.
- Installing `XSTRIG.Civ7Save` **replaces every Civ 7 single-player save for the selected console user profile**. Use a separate local user profile on the Switch 2 for Civ 7 to keep your main profile's saves untouched, and never choose `Load Game` in the same game session right after writing.

## Verified reference configuration

| Component | Verified version |
|---|---|
| Switch 2 | FW 23.0.1 |
| Entry point | Civ 7 for Switch 1, physical 1.0.0 |
| Board | ESP32-S3-DevKitC-1 N16R8 |
| Memory card | microSD Express (recommended) |
| Civ-Autoloader | 1.6.1 beta |
| kaiHEN | SeanHeuc 20261208.1 |
| N Launcher | 0.0.45 |
| nx2-flow | 0.8.2 |
| NS2xUSBDirect | 0.6.1-RC1 |

Verified: persistent save installation, kaiHEN and hbmenu launch, exFAT detection, large NUP transfers over USB, and **ELDEN RING Tarnished Edition 1.0.1 via N Launcher Direct Loader + Hogwarts Legacy SW2 Edition**.

Important: exFAT support was **already present** on the reference console. The installation mode of `nx2-exfat-installer` was not used. Do not run exFAT activation blindly on another system.

## Safety rules

- Before running the Civ exploit, read the official [brick-risk documentation](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md). Do not close the game or reboot while the exploit is running; the required actions for `SAFE`, `UNSAFE`, and `UNKNOWN` states differ.
- **microSD Express** is recommended: it avoids the recurring HOS incompatible-card popup when closing games and delivers Switch 2 target read speeds in demanding native titles. Quality brand-name `UHS-I` microSD cards also work in `kaiHEN` (SD bus type does not change the `fsp-srv` brick risk), but never use counterfeit/no-name cards or flashcarts (`MIG Switch`) in place of an original Civ 7 cartridge.
- Never publish `prod.keys`, key values, `keys.bin`, personal paths, or secret dumps.
- Do not add links to pirated packages, keys, or illegal content sources.
- Do not flash the ESP32, format the microSD, or update working components without a reason.
- Do not install unsigned system titles or HOME forwarders for convenience.
- Keep `.DS_Store`, `._*`, `.Spotlight-V100`, `.Trashes`, `.fseventsd`, and `__MACOSX` off the microSD.
- Do not download a large game back to the computer merely to hash it: verify its exact remote path and size after USB transfer.

## Frequently asked questions

<details>
<summary><strong>Do I need internet access or a connection to Nintendo servers?</strong></summary>

No. Do not connect the console to Nintendo services or restore internet access for updating or launching. Before updating a stock Switch 2, delete every saved Wi-Fi network. `N-Hole` has no internet uplink and does not forward traffic outside.

</details>

<details>
<summary><strong>What should I do after fully powering off the console?</strong></summary>

Run Stage 2 once after each full power cycle:

1. Insert the microSD and power on the console.
2. Launch Civ 7 under the profile where the autoloader save was installed.
3. Choose **Load Game → `XSTRIG.Civ7Save`**.
4. Wait for `kaiHEN booted` / `Autoloader finished` and a green 100%.
5. Fully close Civ 7.
6. Hold **R** over a suitable game until hbmenu opens.

No BOOT, ESP32, or reflashing is needed for this. If the Civ 7 menu stalls without a connectivity check, power the ESP32, connect the console to `N-Hole`, and do not press BOOT. See [subsequent launches](docs/en/installation.md#subsequent-launches).

</details>

<details>
<summary><strong>Do I need to repeat this after ordinary sleep?</strong></summary>

Ordinary sleep is not a full power-off. Do not rerun the autoloader unnecessarily. Stage 2 is needed after a full power cycle or if the kaiHEN session was otherwise lost.

</details>

<details>
<summary><strong>What is N-Hole, and does the Mac need to join it?</strong></summary>

`N-Hole` is the ESP32's open Wi-Fi access point in idle mode, not a Civ 7 room. It helps the console complete a connectivity check without internet access. When using this mode, the Switch 2 joins `N-Hole`; the Mac does not need to join. The board leaves N-Hole during installation, and the console can rejoin after the board returns to idle. See [N-Hole](docs/en/installation.md#4-what-n-hole-is-and-how-to-use-it).

</details>

<details>
<summary><strong>Do I need to press BOOT or flash the ESP32 every time?</strong></summary>

No. A short BOOT press is only needed for the initial `XSTRIG.Civ7Save` installation (Stage 1). Do not press it during an ordinary `Load Game` (Stage 2). The save itself lives on the console and is not erased by reflashing the ESP32; repeating the BOOT installation is only needed if you updated the Civ-Autoloader version on the board and want to overwrite the save payload on the Switch 2 itself.

</details>

<details>
<summary><strong>How do I open hbmenu, and what is a host?</strong></summary>

After the autoloader finishes, close Civ 7, hold **R** before launching the chosen game, and keep holding it until hbmenu appears. If the normal game opens instead (on the first launch of a title, kaiHEN may only read and cache its `NPDM`/policy), close it and retry while holding **R**. For N Launcher Direct Loader, the game over which hbmenu is opened becomes the host and determines the memory budget and available services.

</details>

<details>
<summary><strong>Where should games be copied, and how do I refresh the list?</strong></summary>

Use NS2xUSBDirect over USB and the `/nx2-flow/games/` folder. On first launch in N Launcher, switch the UI language from Portuguese to English (**L → Idioma do menu / Language → English**) and disable automatic startup update checks there, then choose **− → Folder**, select `/nx2-flow/games/`, and use **X → Refresh** if needed. If you also test the same `.nup` in nx2-flow, note that nx2-flow's default LayeredFS mode unpacks the package and deletes the original `.nup`. See [USB transfers](docs/en/storage-and-usb.md) and [launching games](docs/en/games.md).

</details>

<details>
<summary><strong>Which loader should I use for Switch 2 and Switch 1?</strong></summary>

For native Switch 2 NUP files, start with **N Launcher → Direct Loader → Automatic memory**. Switch 1 NSP/XCI/NSZ and `01...` NUP files use **LayeredFS + a compatible Switch 1 donor**. After a Switch 1 LayeredFS game, reopen N Launcher before launching the donor. nx2-flow crashes have a [separate procedure](docs/en/troubleshooting.md#nx2-flow-layeredfs-crash-or-black-screen).

</details>

<details>
<summary><strong>Which cartridge should I buy as a host/donor for Switch 2 and Switch 1 games?</strong></summary>

Native Switch 2 games (`0400...`) and Switch 1 games (`0100...`) require **separate** cartridges. For an offline Switch 2, buy only a full-data physical cartridge (**never a `Game-Key Card`**): **Mario Kart World** (`192 / 64 MB`) is the top universal Switch 2 host and **Cyberpunk 2077: Ultimate Edition** (`128 / 64 MB`) is the runner-up; do not buy sealed `Game-Key Card` releases (*FF7 Rebirth*, *Hogwarts Legacy SW2*, *Split Fiction*) for an offline console, and skip resource-weak *DK Bananza* (`48 / 0 MB`). For Switch 1 games, pick a pure 64-bit Switch 1 cartridge without a `Switch 2 Edition` (such as **Pokémon Legends: Arceus** with `16 MB SysRes` or **Zelda: Breath of the Wild** without an S2E upgrade); **`Pokémon Legends: Z-A`** and **`Pokémon HOME`** are hard-blocked in N Launcher code, and your *Civ 7* entrypoint cartridge should be kept clean. See [choosing donors and compatibility](docs/en/compatibility.md).

</details>

<details>
<summary><strong>Can I install Civ-Autoloader on a stock 22.x console?</strong></summary>

The target console must run **23.0.1**. For a stock 22.x system, use the separate [offline update guide to 23.0.1 via Civilization VII](docs/en/firmware-update.md): it covers both the console-free Linux / Live USB / VM route (with a compatible USB Wi-Fi adapter) and the CFW Switch 1 route. That guide is documented from upstream (`NX2 Local Updater AIO 1.0.1`) and **was not tested by the guide author**; upstream confirms 22.5.0 → 23.0.1, not every 22.x version.

</details>

<details>
<summary><strong>Is this safe, and does it rule out bans or bricks?</strong></summary>

No such guarantee exists. Do not close the game or reboot while the exploit is running. Actions for `STATE IS SAFE TO RESTART`, `STATE IS UNSAFE`, and `STATE IS UNKNOWN` differ; read the official [BRICK_RISKS.md](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md) beforehand. Do not update working components without separate verification and a rollback plan.

</details>

## License and legal notices

MonkeySwitch2's original documentation and helper scripts are distributed under the [MIT License](LICENSE). Third-party programs referenced by the guide retain their own licenses.

The project is not affiliated with Nintendo. Trademarks belong to their respective owners; the repository contains no keys, firmware, games, piracy links, or branded graphical assets. See [NOTICE.md](NOTICE.md) for details.

The license and disclaimer do not eliminate rightsholder requests or user responsibility. Contribution rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## For agents and contributors

See [AGENTS.md](AGENTS.md) for documentation rules. Russian and English versions must be updated together; verified observations must not be turned into compatibility guarantees.

For test results, use **Issues → New issue → Compatibility report / Отчёт о совместимости**. The form records menu launch, gameplay, saving, reloading, and donor restoration separately.
