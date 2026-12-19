# Preparation, ESP32-S3, and kaiHEN

[README](../../README.en.md) · [Русский](../ru/installation.md)

This section describes a clean installation. If kaiHEN already launches through `XSTRIG.Civ7Save`, do not flash the board or install the save again.

## 1. Requirements

- Nintendo Switch 2: this Civ-Autoloader build supports the target console **only on FW 23.0.1**. For a stock 22.x system, first see [updating through a Switch 1](firmware-update.md); that is not part of the ESP32 installation.
- A physical Civ 7 for Switch 1, version 1.0.0.
- ESP32-S3-DevKitC-1 N16R8: 16 MB flash and 8 MB PSRAM.
- A USB-C data cable.
- A microSD card the console is known to read. If exFAT is unconfirmed, start with FAT32.
- A Mac with Python 3.10+ and `esptool`.
- Your own `prod.keys`, dumped from your **Switch 1** for the ESP32 installation. Never download or publish somebody else's keys.

See the [reference](reference.md) for pinned versions and links.

## 2. Prepare the microSD

1. Back up the card's data.
2. Open `kaiHEN-20261208.1.zip` and copy the **contents of its `sdcard/` folder** to the microSD root. Do not create an additional nested `sdcard/` folder on the card.
3. Verify the minimum layout:

   ```text
   /hbmenu.nro
   /kaihen/bootstrap.bin
   /kaihen/bin/hen/main
   /kaihen/bin/ro/main
   /kaihen/bin/game/main
   /kaihen/lib/...
   /kaihen/system.json
   ```

   The autoloader reads `/kaihen/bootstrap.bin`; if it is missing, stop until you have restored a correct kaiHEN package.
4. If needed, extract N Launcher, nx2-flow, and NS2xUSBDirect from their pinned ZIPs to the root as well.
5. Copy your own key file to:

   ```text
   /switch/prod.keys
   ```

6. Do not copy macOS metadata. Safely eject the card from the computer.

Do not extract the full Ounce firmware archive to the card: it is unnecessary for a normal installation.

## 3. Flash the ESP32-S3

> A full erase removes the previous autoloader save. After reflashing, you must repeat the BOOT save-installation stage.

Extract `Civ-Autoloader-esp32-1.6.1-beta.zip` and enter the package directory. The images and `flash_prebuilt.py` must be next to each other.

Find the serial port:

```bash
ls /dev/cu.usbmodem*
```

Validate the package and keys without writing:

```bash
python3 flash_prebuilt.py --check \
  --keys /path/to/prod.keys \
  --port /dev/cu.usbmodemXXXX
```

If validation succeeds, flash the board:

```bash
python3 flash_prebuilt.py \
  --keys /path/to/prod.keys \
  --port /dev/cu.usbmodemXXXX
```

The script:

- verifies image SHA-256 hashes;
- builds a 76-byte CRC-checked key blob from four required keys;
- fully erases the flash;
- writes the bootloader, partition table, application, payloads, and key blob;
- removes the temporary `keys.bin` unless `--keep-keys` is specified.

Do not use `--keep-keys` without a reason. Never print the key file or generated blob to a terminal/log.

### If esptool cannot connect

1. Hold BOOT.
2. Tap RESET.
3. Release BOOT.
4. Retry the connection.

If writing has already completed with `Hash of data verified` but the board did not restart because of a watchdog/reset issue, do not write the images again: press RESET once first. Use a `--before no-reset --after no-reset` variant only from a separately verified package rather than improvising a command.

## 4. What N-Hole is and how to use it

`N-Hole` is the **ESP32's open Wi-Fi access point in idle mode**, not the name of a room inside Civ 7. According to the official documentation, it uses `192.168.4.1`, answers Nintendo connectivity checks, and lets Civ 7 remain responsive without internet access.

- No password is required.
- If you use N-Hole for the connectivity check, **the Switch 2 itself** joins it through the console's Wi-Fi settings. The Mac does not need to join; doing so is only useful for separate services on the same local network.
- Do not use a phone hotspot, home internet, or SIM cards for this.
- The ESP32 receives USB power but **does not physically connect to the Switch 2**.
- After a short BOOT press, the board leaves N-Hole and joins the Civ 7 lobby. The `N-Hole` Wi-Fi network temporarily disappearing during installation is expected. Once the board returns to idle, the console can rejoin N-Hole.

### Initial persistent-save installation

> **Installation replaces every Civilization VII single-player save with one `XSTRIG.Civ7Save`.** Back them up using an available method beforehand. If existing saves matter and have not been copied, do not continue.

1. Insert the prepared microSD into the Switch 2.
2. Power the ESP32 through a Mac, charger, or power bank.
3. Disable airplane mode on the console.
4. If you use N-Hole for a stable offline Civ 7 connectivity check, wait for the open Wi-Fi network and connect the Switch 2 to it:

   ```text
   System Settings → Internet → N-Hole
   ```

   If the network is already saved, the console may connect automatically. Do not look for `N-Hole` in the Civ 7 game-room list. If the lobby already opens reliably without it, the official quick start does not make this connection a mandatory separate stage.
5. Launch Civ 7 and open:

   ```text
   MULTIPLAYER → WIRELESS → CREATE GAME → HOST LOBBY
   ```

6. Leave the lobby open. Press **BOOT** on the ESP32 once **briefly**; approximately 50 ms is enough, so do not hold the button.
7. The board leaves N-Hole, finds the lobby, sends the payload, and streams the save. Wait for the console to display:

   ```text
   Install finished
   Restart Civ7 then Load Game
   ```

   Do not power off the console while it is writing. **Do not choose `Load Game` in the same game session:** proceeding directly to the FS stage can freeze the console.
8. Fully close Civ 7 and launch it again.
9. Choose **Load Game** and load:

   ```text
   XSTRIG.Civ7Save
   ```

10. Wait for `kaiHEN booted`, `Autoloader finished`, and a green 100%.
11. Close Civ 7.

### Subsequent launches

After installation, the official Stage 2 is **Civ 7 → Load Game → `XSTRIG.Civ7Save`**. The save is offline and does not wait for a network after the autoloader. Do not press BOOT again: the save is already installed and the board does not need a full reflash.

N-Hole is not a reinstallation. It can be used as a helper idle mode if Civ 7 stalls because of an offline connectivity check: power the board, connect the console to `N-Hole`, and **do not press BOOT**. After a full console power cycle, Stage 2 runs again.

## 5. Open hbmenu

1. Hold **R** before launching the chosen installed game.
2. Keep holding R until hbmenu appears.
3. If the game itself opens, close it and retry.
4. If the first launch only captured policy, repeat the launch with R.

For N Launcher Direct Loader, the title over which hbmenu is opened becomes the host process.

## 6. Ten-attempt error and safety states

The following message may appear:

```text
Stopped after 10 attempts; user storage access was not verified
```

**Do not close the game or reboot the console while the exploit is still running.** Read the final state on the screen first. The current official rules are documented in [BRICK_RISKS.md](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md).

| Final state | Action |
|---|---|
| `STATE IS SAFE TO RESTART` | No dirty cache entry remains, but this does not mean zero risk. For another attempt, the official guidance identifies a hard reboot as the lowest-risk exit and the way to obtain a fresh heap: hold Power for approximately 15 seconds. Do not change performance settings before the next attempt; do not press BOOT again. |
| `STATE IS UNSAFE` | Do not close the game or perform a normal shutdown. Hard-reboot now by holding Power for approximately 15 seconds. |
| `STATE IS UNKNOWN`, a crash, or an unclear state | Assume the worst and hard-reboot by holding Power for approximately 15 seconds. Do not start another attempt before rebooting. |

If a crash occurs between `FREEZE:` and its matching `THAW:` line, the game threads may remain suspended. Close the game through HOME if the system responds; if the console itself does not respond, use a hard reboot.

Next: [exFAT and USB](storage-and-usb.md).
