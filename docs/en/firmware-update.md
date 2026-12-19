# Updating a stock Switch 2 from 22.x to 23.0.1 through a Switch 1

[README](../../README.en.md) · [Русский](../ru/firmware-update.md)

This route uses **NX2 Local Updater AIO 1.0.1** and the native **Match Version with Local Users** function. It is not the Civ exploit: no ESP32, N-Hole, Mac, kaiHEN on the target console, or internet connection is required.

## 1. Verification status

| Question | What is confirmed |
|---|---|
| What the toolchain author tested | Stock Switch 2: **22.5.0 → 23.0.1** through a CFW Switch 1, fully offline; also **21.0.1 → 23.0.1**. In the discussion, the author clarifies that 22.5.0 was tested once |
| Whether every 22.x version was tested | **No.** Version 22.5.0 is specifically documented; other 22.x versions cannot be guaranteed |
| Whether this update was performed for this guide | No; the instructions are based on the upstream HOWTO and AIO 1.0.1 sources |
| Whether a PC is needed during the update | No |
| Whether a game is needed on the Switch 1 | No |
| Whether a carrier game is needed on the Switch 2 | Yes, on HOME; Mario Kart 8 Deluxe is the default, while Civ 7 can be configured |

A firmware update can damage the console or its data. Do not remove power while the update is being applied. Do not use this guide for a downgrade or to repeat an update on an already updated console.

## 2. Requirements

1. A stock Switch 2 running 22.x. “Stock” means no CFW, not that a factory reset is required.
2. A CFW Switch 1 capable of launching homebrew from **Album**.
3. A Switch 1 microSD card with approximately **800 MB** free.
4. `nx2-local-updater.nro` from AIO 1.0.1.
5. Your own `prod.keys`, dumped from that Switch 1.
6. An extracted Switch 2 **23.0.1** firmware folder containing `.cnmt`, `.cnmt.nca`, and `.nca` files.
7. A carrier game on the Switch 2 supporting *Match Version with Local Users*:
   - the best-verified upstream Switch 1-server option is **Mario Kart 8 Deluxe**;
   - Civ 7 Switch 1 physical 1.0.0 can be specified in `config.ini`, but that specific Switch 1 + Civ carrier combination is not separately confirmed in the upstream HOWTO.

The Switch 1 standalone route needs **neither** a Switch 1 firmware dump nor `PC_SERVER` or `SWITCH2_INSTALLER`.

## 3. Internet isolation

Before disabling airplane mode on the Switch 2:

1. Open:

   ```text
   System Settings → Internet → Internet Settings
   ```

2. Delete **all saved Wi-Fi networks**. The console must have no route to Nintendo servers.
3. Do not add a home network, phone hotspot, or N-Hole: none participates in this route.
4. Charge both consoles and place them near each other.

If an earlier update was started/interrupted and `2211-0525` appears, see the error section below. Do not perform a factory reset.

## 4. Prepare the Switch 1 microSD

Layout:

```text
sdmc:/switch/nx2-local-updater/
  nx2-local-updater.nro
  prod.keys
  config.ini                  # optional; used to change the carrier
  firmwares/
    NX2_23_0_1/
      *.cnmt
      *.cnmt.nca
      *.nca
```

Rules:

- Copy the NRO from `SWITCH1_SERVER/SD_CARD/switch/nx2-local-updater/`.
- `prod.keys` belongs directly inside `/switch/nx2-local-updater/`.
- Extract the firmware: a ZIP inside `firmwares/` does not replace the folder of files.
- One firmware folder is selected automatically; multiple folders produce a selection menu.
- Do not copy macOS metadata.
- Never publish `prod.keys`, firmware, or logs containing secrets.

### NRO verification

The AIO 1.0.1 file's SHA-256 is:

```text
660aa35ec66b7a3588d6526888584f251cbf6ff2c29055d1ca9c7153760127b1
```

On a Mac:

```bash
shasum -a 256 /path/to/nx2-local-updater.nro
```

### Switch 1 keys on HOS 20+

Classic Lockpick_RCM may lack key generations 13–16. For Switch 1 HOS 20.0.0+, upstream requires a current dump using Lockpick_RCM_PRO or Lockpick_RCM 1.9.20+. If `Missing key_area_key_*` appears, stop and refresh the key dump; do not continue with an incomplete file.

## 5. Carrier: choose one option

### Option A — Mario Kart 8 Deluxe, best-verified

No `config.ini` is needed. Defaults:

```ini
carrier_title_id=0x0100152000022000
carrier_version=0x40000
carrier_display_version=4.0.1
nickname=NX2Updater
variation_id=12
group_id=8
auto_start=0
```

### Option B — Civilization VII Switch 1 physical 1.0.0

Create `/switch/nx2-local-updater/config.ini`:

```ini
carrier_title_id=0x0100C3601518C000
carrier_version=0
carrier_display_version=1.0.0
nickname=NX2Updater
variation_id=12
group_id=8
auto_start=0
```

This carrier change is supported by the configuration, but is not a separately documented Switch 1 standalone end-to-end test. Do not change `variation_id`, `group_id`, and other parameters at the same time.

## 6. Step-by-step update

> On the Switch 1, open the NRO only through **Album → Homebrew Menu**. Do not use R + game / Title Override: `ldnCreateNetwork` may return `0xc2cb`.

1. Confirm that all saved Wi-Fi networks are deleted on the Switch 2 and **airplane mode is off**.
2. Disable third-party sysmodules and ExeFS IPS patches on the Switch 1; `ldn_mitm` must not intercept LDN. Upstream tested with zero sysmodules and IPS patches.
3. Open on the Switch 1:

   ```text
   Album → Homebrew Menu → NX2 Local Updater
   ```

   The expected mode is `AppletType: 2` / Applet Mode.
4. Wait for firmware validation, usually about 15 seconds:

   ```text
   Firmware VALIDATED: ... SHA-256 OK!
   ```

   If validation is absent or fails, do not continue.
5. Press **A — Stock Switch 2 Update**.
6. On the Switch 2, highlight the chosen carrier game on HOME, then:

   ```text
   + → Software Update → Match Version with Local Users → Join → NX2Updater
   ```

7. Wait for the Switch 1 to display:

   ```text
   lcs: Lobby ready! Press [A] to trigger Switch 2 update
   ```

   Only then press **A** on the Switch 1.
8. Confirm the update on the Switch 2.
9. Do not cancel the process:
   - Phase 1: approximately one minute, with progress possibly remaining at 0%;
   - Phase 2: usually 4–6 minutes of firmware transfer;
   - the console then reboots.
10. After rebooting, check the version in System Settings. The expected version is **23.0.1**.
11. Do not restore saved Wi-Fi networks or connect to Nintendo services.

## 7. Errors

| Error | Cause and action |
|---|---|
| `0xc2cb` on the Switch 1 | The NRO was launched through Title Override. Relaunch through Album/Applet Mode. |
| `NX2Updater` group is not visible | Check airplane mode OFF, console proximity, and exact carrier Title ID/version matching the selected game. Disable LDN MITM/sysmodules. |
| `2211-0525` immediately after the popup | Version+exFAT already match, or a stale SystemUpdateTask remains. Boot the Switch 2 into Maintenance Mode by holding Vol+ and Vol− while powering on, then simply power off without reset/wipe. |
| `Missing key_area_key_*` | Incomplete/outdated `prod.keys`; make a current dump on the Switch 1. |
| `Incomplete / CORRUPTED firmware NCA` | A `.cnmt`/`.nca` is missing or corrupted. Recopy the firmware and wait for successful SHA-256 validation. |
| An error before `Firmware VALIDATED` | Do not proceed to the Switch 2: fix the file set first. |

For an error not listed here, save the exact code and last completed stage. Do not power off during active transfer/application.

## 8. After updating

1. Confirm version 23.0.1.
2. Only then proceed to [Civ-Autoloader and kaiHEN installation](installation.md).
3. Do not treat the version number alone as proof of exFAT support: check `has_exfat` using the [storage section](storage-and-usb.md).
4. This guide provides no safe downgrade; do not attempt a rollback through factory reset.

## Sources

- [NX2 Local Updater AIO 1.0.1 — author's thread](https://gbatemp.net/threads/updating-a-switch-2-to-23-0-1-from-a-modded-switch-1.686892/)
- [Pinned AIO 1.0.1 snapshot and HOWTO](https://github.com/zeff9801/nx2-local-updater-macos/tree/0faac516ff588c30080610264f01e08a0e998e22)
- [Upstream provenance and original archive SHA-256](https://github.com/zeff9801/nx2-local-updater-macos/blob/0faac516ff588c30080610264f01e08a0e998e22/UPSTREAM.md)
