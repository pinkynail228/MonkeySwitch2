# Offline update of a stock Switch 2 from 22.x to 23.0.1 via Civilization VII

[README](../../README.en.md) · [Русский](../ru/firmware-update.md)

> **Status: not tested by the author of this guide.** The reference console for this project was already on FW 23.0.1, so no system update was run on it. All procedures below are compiled from the official documentation and source code of the pinned **NX2 Local Updater AIO 1.0.1** package (snapshot `0faac516`).

Both primary routes use the built-in **Match Version with Local Users** system feature and a physical **Civilization VII for Switch 1, version 1.0.0** cartridge (`0x0100C3601518C000`) — the exact same game later used as the Civ-Autoloader and kaiHEN entry point. No other carrier games are needed. During the update, **do not launch the game itself** on the Switch 2 (simply highlight its icon on HOME); internet access, N-Hole, and kaiHEN on the target console are not used.

## 1. Route comparison and verification status

| Route | Local update host | Switch 1 console required at runtime | Verification status |
|---|---|---|---|
| **Route A — Linux / Live USB / VM** (`PC_SERVER/serve_ldn_matching.sh`) | Linux PC (`nl80211`) with a compatible external USB Wi-Fi adapter | **No** (requires your previously dumped Switch 1 `prod.keys` and a Switch 1 `17.0.0–23.5.0` firmware dump) | **Not tested by the guide author.** In upstream AIO 1.0.1, the exact `Linux + RTL8192EU + Civilization VII 1.0.0 cartridge` setup is confirmed end-to-end by the tool author on a brand-new stock Switch 2 (**22.5.0 → 23.0.1**) |
| **Route B — CFW Switch 1** (`SWITCH1_SERVER/nx2-local-updater.nro`) | A CFW Switch 1 console (launched from **Album**), with no PC involved | **Yes** (no Switch 1 firmware dump is needed; `prod.keys` alone is sufficient) | **Not tested by the guide author.** The standalone Switch 1 server is confirmed end-to-end upstream (`21.0.1 → 23.0.1` and `22.5.0 → 23.0.1`); configuring Civilization VII via `config.ini` is natively supported in code, though not separately highlighted as an end-to-end HOWTO run |
| **Third-party ESP32-S3 wrappers** (reference note, see Section 6) | PC + ESP32-S3 board acting as a USB Wi-Fi/LDN radio bridge | **No** (requires the same `prod.keys` and Switch 1 firmware dump) | **Outside the pinned MonkeySwitch2 stack and not tested by the author** |

Important boundaries:

- Upstream documents **22.5.0 → 23.0.1** (clarifying in discussion that 22.5.0 was tested once) and **21.0.1 → 23.0.1**. Every intermediate `22.x` version cannot be guaranteed.
- Any firmware update carries risk to the console and its data. Never remove power while an update is being applied, and never use this guide for a downgrade or to re-run an update on an already updated console.

## 2. Common requirements and files

1. A stock Switch 2 running `22.x` (“stock” means no CFW, not that a factory reset is needed).
2. A physical **Civilization VII for Switch 1, version 1.0.0** cartridge (`0x0100C3601518C000`) inserted into the Switch 2 so its icon appears on the HOME menu.
3. The **NX2 Local Updater AIO 1.0.1** package (snapshot `0faac516`; original `AIO_nx2-local-updater_1.0.1.zip` SHA-256: `6d239c77b94235a7441833d266e8503ce88297baf5e6db0a4c3f87b2cf37372d`).
4. An extracted Switch 2 **23.0.1** firmware folder (~771.5 MB containing `.cnmt`, `.cnmt.nca`, and `.nca` files). An unextracted `.zip` inside `firmwares/` will not work.
5. Your own `prod.keys`, dumped from your Switch 1:
   - classic `Lockpick_RCM` stops at HOS `19.0.0` (key generation 12);
   - if your Switch 1 console or Switch 1 firmware dump is on **HOS 20.0.0+**, dump current keys with `Lockpick_RCM_PRO` or `Lockpick_RCM 1.9.20+` (key generations 13–16). If `Missing key_area_key_*` appears, stop and refresh the key dump.
6. **Additionally for Route A only (Linux without a Switch 1 console):** a Switch 1 firmware dump from **17.0.0–23.5.0** (`NX1_FW/` folder or `NX1_FW.zip` / `Firmware.*.zip`) matching your `prod.keys`. The script extracts protocol secrets from its system modules (`ns`, `qlaunch`, `ldn`, `es`) strictly in RAM without persisting secrets to disk.

Never publish `prod.keys`, firmware files, or unsanitized logs.

## 3. Air-gap isolation on Switch 2 (mandatory for any route)

Before disabling airplane mode on the Switch 2:

1. Open on the Switch 2:

   ```text
   System Settings → Internet → Internet Settings
   ```

2. Delete **all saved Wi-Fi networks** so the console has zero routes to Nintendo servers.
3. Do not add a home Wi-Fi network, phone hotspot, or `N-Hole` — local version matching communicates directly over `LDN`.
4. Turn airplane mode off (**Airplane Mode: OFF**) so local wireless communication is enabled.
5. If an earlier system update was started or interrupted on the console and `2211-0525` appears immediately, boot the Switch 2 into **Maintenance Mode** (hold `Vol+` and `Vol−` while powering on), then simply power off **without resetting or wiping any data**.
6. Charge the Switch 2 (and the Switch 1 for Route B) and keep the console close to the USB Wi-Fi adapter or second console.

## 4. Route A — Without a Switch 1 console: Linux PC, Live USB, or VM

`PC_SERVER/serve_ldn_matching.sh` runs all three layers of Nintendo's *Local Version Matching* stack on a compatible Linux Wi-Fi adapter: an `nl80211` AP + passive `ldn_mon` interface, the `nn::lcs` lobby (`TCP 55555`), and the `nim` firmware delivery server (`TCP 55556`).

### Runtime environment and USB Wi-Fi adapter requirements

You can run `PC_SERVER` in one of three ways:

- natively on a Linux desktop or laptop (kernel with `nl80211`/`mac80211`);
- from a bootable **Ubuntu Live USB** stick on an x86 computer (no disk installation and no hypervisor USB layer);
- inside a Linux virtual machine on macOS or Windows (**UTM**, **VMware Fusion**, **Parallels**, **VirtualBox**) using direct **USB passthrough of an external USB Wi-Fi adapter** into the Linux guest. A Mac's internal Wi-Fi chip cannot be passed through for Linux `nl80211` AP + monitor mode — an external USB dongle is required.

Wi-Fi adapter requirements (2.4 GHz supporting `AP`, `monitor`, and `CONTROL_PORT_OVER_NL80211` simultaneously):

- **confirmed end-to-end upstream:** **Realtek `RTL8192EU`** chipset using the in-kernel `rtl8xxxu` driver (for example, `TP-Link TL-WN823N v2/v3`);
- **documented alternatives:** MediaTek (`mt76` / `mt7921u`) and Atheros (`ath9k_htc`) adapters;
- **not recommended:** internal Intel cards (`iwlwifi`), which typically drop LDN/AP management frames.

### Preparing packages and the PC_SERVER folder

Install the required packages on Linux (Ubuntu / Debian example):

```bash
sudo apt update
sudo apt install python3 python3-cryptography iw iproute2
```

Place your files inside `PC_SERVER/` from AIO 1.0.1 for automatic discovery:

```text
PC_SERVER/
  serve_ldn_matching.sh
  nx2_ldn_server.py
  prod.keys                 # your own Switch 1 prod.keys
  NX1_FW/                   # Switch 1 firmware folder (17.0.0–23.5.0) or NX1_FW.zip
  firmwares/
    NX2_23_0_1/             # extracted Switch 2 23.0.1 firmware
      *.cnmt
      *.cnmt.nca
      *.nca
```

*(You can also keep those files elsewhere and pass `--prod-keys`, `--nx1-fw`, and `--fw-dir` explicitly.)*

Before broadcasting, verify adapter compatibility and run the offline key + firmware catalog self-test (neither command requires `sudo`):

```bash
cd PC_SERVER
./serve_ldn_matching.sh --list-ifaces
python3 nx2_ldn_server.py --self-test
```

In `--list-ifaces`, your adapter should show `yes` under `AP`, `MON`, and `CTRL` with status `RECOMMENDED`. The `--self-test` command must finish with `[PASS] nx2_ldn_server offline self-test complete`. Do not proceed if either check fails.

### Step-by-step update via Linux and Civilization VII

1. Start the LDN server while explicitly passing the **Civilization VII 1.0.0** Title ID and display version (omitting these flags defaults to Mario Kart 8 Deluxe):

   ```bash
   cd PC_SERVER
   ./serve_ldn_matching.sh \
     --carrier-tid 0x0100C3601518C000 \
     --carrier-ver 1.0.0
   ```

   The script elevates via `sudo`, temporarily marks only the chosen USB Wi-Fi interface `unmanaged` in `NetworkManager` (leaving other interfaces untouched and restoring it on `Ctrl+C`), and opens `TCP 55555:55556` for `169.254.0.0/16` if `ufw` is active. With multiple adapters, specify `--iface <ifname>`. Add `--manual` if you want the server to pause in the lobby until you press `Enter`.
2. Wait for NCA SHA-256 indexing (`has_exfat=True`) and the ready prompt:

   ```text
   Ready! On Switch 2 HOME: highlight carrier game (0x0100c3601518c000) -> '+' -> Software Update -> Match Version with Local Users -> Join 'PCUpdater'.
   ```

3. On the **Switch 2** (saved Wi-Fi networks deleted, airplane mode off, Civilization VII cartridge inserted), highlight **Civilization VII** on the HOME menu (**do not launch the game**) and select:

   ```text
   + → Software Update → Match Version with Local Users → Join → PCUpdater
   ```

4. Confirm the system update popup on the Switch 2 and do not interrupt the transfer:
   - **Phase 1 (~65–70 seconds):** registers roughly 150 `.cnmt.nca` files while progress may remain at `0%`;
   - **Phase 2 (~4–6 minutes):** streams ~771.5 MB of firmware over local wireless and reboots automatically.
5. After rebooting, confirm version **23.0.1** in `System Settings` and stop the PC server with `Ctrl+C`.

## 5. Route B — Using a CFW Switch 1 (no PC needed)

If you have a CFW Switch 1, it can host the update directly through `nx2-local-updater.nro`. No computer, USB Wi-Fi dongle, or Switch 1 firmware dump is needed for this route.

### Preparing the Switch 1 microSD

Ensure roughly **800 MB** of free space on the Switch 1 microSD card and create the following layout (without macOS metadata):

```text
sdmc:/switch/nx2-local-updater/
  nx2-local-updater.nro
  prod.keys
  config.ini
  firmwares/
    NX2_23_0_1/
      *.cnmt
      *.cnmt.nca
      *.nca
```

Verify the SHA-256 hash of `nx2-local-updater.nro` from `SWITCH1_SERVER/SD_CARD/switch/nx2-local-updater/` in AIO 1.0.1 (`660aa35ec66b7a3588d6526888584f251cbf6ff2c29055d1ca9c7153760127b1`):

```bash
shasum -a 256 /path/to/nx2-local-updater.nro
```

Because `nx2-local-updater.nro` compiles in Mario Kart 8 Deluxe defaults (including a non-zero `carrier_size`), you must create `/switch/nx2-local-updater/config.ini` to advertise **Civilization VII Switch 1 physical 1.0.0**:

```ini
carrier_title_id=0x0100C3601518C000
carrier_version=0
carrier_size=0
carrier_display_version=1.0.0
nickname=NX2Updater
variation_id=12
group_id=8
auto_start=0
```

Do not modify `variation_id`, `group_id`, and other fields at the same time. A single `NX2_23_0_1/` folder inside `firmwares/` is selected automatically.

### Step-by-step update from Switch 1 via Civilization VII

> On the Switch 1, launch `nx2-local-updater.nro` **strictly from Album → Homebrew Menu** (Applet Mode, `AppletType: 2`). Launching via `R` + game (Title Override) triggers an `ldn` `control.nacp` check and fails with `0xc2cb`.

1. On the **Switch 1**, disable third-party sysmodules and ExeFS IPS patches (`ldn_mitm` must not intercept LDN; upstream tested with zero sysmodules and patches).
2. Open `Album → Homebrew Menu → NX2 Local Updater` on the Switch 1 and wait (~15 seconds) for firmware validation:

   ```text
   Firmware VALIDATED: ... SHA-256 OK!
   ```

   Do not continue if validation is missing or fails.
3. Press **A — Stock Switch 2 Update** on the Switch 1.
4. On the **Switch 2** (saved Wi-Fi networks deleted, airplane mode off, Civilization VII cartridge inserted), highlight **Civilization VII** on the HOME menu (**without launching the game**) and open:

   ```text
   + → Software Update → Match Version with Local Users → Join → NX2Updater
   ```

5. Wait until the Switch 1 displays:

   ```text
   lcs: Lobby ready! Press [A] to trigger Switch 2 update
   ```

   Only then press **A** on the Switch 1.
6. Confirm the update on the Switch 2 and wait through Phase 1 (~1 minute at `0%`), Phase 2 (~4–6 minutes of transfer), and the automatic reboot into **23.0.1**.

## 6. Reference note: third-party ESP32-S3 radio-bridge wrappers

Because `PC_SERVER` in AIO 1.0.1 relies on Linux `nl80211` and a compatible USB Wi-Fi adapter, community wrappers have also emerged (notably the Windows front-end `kazumogux/nx2-windows-esp32`) that offload the low-level Wi-Fi/LDN radio role onto an **ESP32-S3** development board (16 MB flash over its native USB port) while still using `Match Version with Local Users`, your own `prod.keys`, a Switch 1 firmware dump, the Switch 2 `23.0.1` firmware folder, and selectable carriers including `Civ7`.

Those third-party projects **are not part of the pinned MonkeySwitch2 reference stack and have not been tested by the guide author**. If you explore them, review their source code, current limitations, and release checksums independently.

## 7. Troubleshooting errors

| Symptom or code | Route | Cause and action |
|---|---|---|
| `No compatible Wi-Fi adapter found` or `iwlwifi` failures | Route A (Linux) | The adapter lacks `AP` + `monitor` + `CONTROL_PORT_OVER_NL80211`, or internal Intel `iwlwifi` is dropping LDN frames. Use a supported USB dongle (`RTL8192EU`/`rtl8xxxu`, `mt76`, `ath9k_htc`) and verify USB passthrough in a VM. |
| `2211-0033` when joining the group | Route A (Linux) | LDN `AuthRequest` / `Challenge` failure. Verify that `prod.keys` matches `NX1_FW` using `python3 nx2_ldn_server.py --self-test`. |
| Hangs after `LDN Station AUTHORIZED` with no `LCS TCP` | Route A (Linux) | The Wi-Fi driver is dropping `ToDS` packets or a firewall is blocking ports. Inspect with `--sniff-diag`, retry with `--mode ap-tap`, and allow `TCP 55555:55556`. |
| `0xc2cb` when creating the network | Route B (Switch 1) | The NRO was launched via Title Override (`R` + game). Relaunch strictly through `Album` (Applet Mode). |
| `PCUpdater` / `NX2Updater` group is not visible on Switch 2 | Both routes | Confirm Switch 2 airplane mode is OFF, devices are close together, Civilization VII is highlighted on HOME (not running), Route A passed `--carrier-tid 0x0100C3601518C000 --carrier-ver 1.0.0` (try `--channel 6` or `11`), or Route B has `config.ini` and `ldn_mitm` disabled. |
| `2211-0525` immediately after the update popup | Both routes | Version `23.0.1` + exFAT already match, or a stale `SystemUpdateTask` remains. Boot the Switch 2 into Maintenance Mode (`Vol+` and `Vol−` at power-on) and simply power off without resetting/wiping. |
| `Missing key_area_key_*` | Both routes | Incomplete or outdated `prod.keys` for HOS `20.0.0+`. Re-dump with `Lockpick_RCM_PRO` / `Lockpick_RCM 1.9.20+` (or point Route A `--nx1-fw` to a `17.0.0–19.0.0` dump). |
| `Incomplete / CORRUPTED firmware NCA` | Both routes | A `.cnmt`/`.nca` inside `firmwares/NX2_23_0_1/` is missing or corrupted. Recopy the firmware folder and wait for successful SHA-256 verification before connecting the Switch 2. |

For any error not listed above, record the exact code and last completed log stage. Never force-power-off the console while an update is actively applying.

## 8. After updating

1. Confirm in `System Settings` that the console is on **23.0.1**, and do not restore saved Wi-Fi networks.
2. Proceed to [Civ-Autoloader and kaiHEN installation](installation.md). If you updated via Route B and already have a CFW Switch 1, note that upstream Civ-Autoloader also ships `Civ-Autoloader-S1.nro` (initial save injection from Switch 1 without an ESP32) and `Civ-Autoloader-S2.nro` (updating the save from inside kaiHEN), while this guide documents the verified ESP32-S3 reference route.
3. Do not treat the version number alone as proof of exFAT support: verify `has_exfat` using the [storage section](storage-and-usb.md).
4. This guide provides no safe downgrade; do not attempt to roll back the system through a factory reset.

## Sources

- [NX2 Local Updater AIO 1.0.1 — author's thread](https://gbatemp.net/threads/updating-a-switch-2-to-23-0-1-from-a-modded-switch-1.686892/)
- [Pinned AIO 1.0.1 snapshot, HOWTO, and PC_SERVER / SWITCH1_SERVER sources](https://github.com/zeff9801/nx2-local-updater-macos/tree/0faac516ff588c30080610264f01e08a0e998e22)
- [Upstream provenance and original archive SHA-256](https://github.com/zeff9801/nx2-local-updater-macos/blob/0faac516ff588c30080610264f01e08a0e998e22/UPSTREAM.md)
