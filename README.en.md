# MonkeySwitch2

**[Русская версия](README.md)**

A practical guide to configuring your own Nintendo Switch 2 with Civ-Autoloader on ESP32-S3, kaiHEN, N Launcher, and nx2-flow. It also covers exFAT, USB file transfers, saves, mods, and translations.

> **Project status:** experimental toolchain. Compatibility with every game, freedom from bans/bricks, and data safety cannot be guaranteed. Make backups and change only one variable at a time.

## Frequently asked questions

<details>
<summary><strong>Do I need internet access or a connection to Nintendo servers?</strong></summary>

No. Do not connect the console to Nintendo services or restore internet access for updating or launching. Before updating a stock Switch 2, delete every saved Wi-Fi network. `N-Hole` has no internet uplink and does not forward traffic outside.

</details>

<details>
<summary><strong>What should I do after fully powering off the console?</strong></summary>

Run Stage 2 once after each full power cycle:

1. Insert the microSD and power on the console.
2. Launch Civ 7.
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

`N-Hole` is the ESP32's open Wi-Fi access point in idle mode, not a Civ 7 room. It helps the console complete a connectivity check without internet access. When using this mode, the Switch 2 joins `N-Hole`; the Mac does not need to. The board leaves N-Hole during installation, and the console can rejoin after the board returns to idle. See [N-Hole](docs/en/installation.md#4-what-n-hole-is-and-how-to-use-it).

</details>

<details>
<summary><strong>Do I need to press BOOT or flash the ESP32 every time?</strong></summary>

No. A short BOOT press is only needed for the initial autoloader-save installation. Do not press it during an ordinary `Load Game`. Flashing is only for recovery or an intentional firmware change; a full erase requires repeating the BOOT save installation.

</details>

<details>
<summary><strong>Are saves affected?</strong></summary>

Yes: installing `XSTRIG.Civ7Save` **replaces every Civ 7 single-player save**. Back them up first. Saves from games running through N Launcher Direct Loader are stored separately in `/switch/n-launcher/<title-id>/save/`; this is neither Nintendo Cloud nor automatic synchronization with another console.

</details>

<details>
<summary><strong>How do I open hbmenu, and what is a host?</strong></summary>

After the autoloader finishes, close Civ 7, hold **R** before launching the chosen game, and keep holding it until hbmenu appears. If the game opens normally, retry. The first launch sometimes captures only policy. For N Launcher Direct Loader, the game over which hbmenu is opened becomes the host and affects available memory and services.

</details>

<details>
<summary><strong>Where should games be copied, and how do I refresh the list?</strong></summary>

Use NS2xUSBDirect over USB and the shared `/nx2-flow/games/` folder. In N Launcher, choose **− → Folder**, select that folder, and use **X → Refresh** if needed. After a large transfer, verify the exact path and size instead of downloading the file back merely to hash it. See [USB transfers](docs/en/storage-and-usb.md).

</details>

<details>
<summary><strong>Which loader should I use for Switch 2 and Switch 1?</strong></summary>

For native Switch 2 NUP files, start with **N Launcher → Direct Loader → Automatic memory**. Switch 1 NSP/XCI/NSZ and `01...` NUP files use **LayeredFS + a compatible Switch 1 donor**. After a Switch 1 LayeredFS game, reopen N Launcher before launching the donor. nx2-flow crashes have a [separate procedure](docs/en/troubleshooting.md#nx2-flow-layeredfs-crash-or-black-screen).

</details>

<details>
<summary><strong>Can I install Civ-Autoloader on a stock 22.x console?</strong></summary>

The target console must run **23.0.1**. For a stock 22.x system, use the separate [update guide through a CFW Switch 1](docs/en/firmware-update.md). Upstream confirms 22.5.0 → 23.0.1, not every 22.x version. The update itself needs neither an ESP32 nor internet access.

</details>

<details>
<summary><strong>Is this safe, and does it rule out bans or bricks?</strong></summary>

No such guarantee exists. Do not close the game or reboot while the exploit is running. Actions for `STATE IS SAFE TO RESTART`, `STATE IS UNSAFE`, and `STATE IS UNKNOWN` differ; read the official [BRICK_RISKS.md](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md) beforehand. Do not update working components without separate verification and a rollback plan.

</details>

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
