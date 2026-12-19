# Preparation, ESP32-S3, and kaiHEN

[README](../../README.en.md) · [Русский](../ru/installation.md)

This section describes a clean installation. If kaiHEN already launches through `XSTRIG.Civ7Save`, do not flash the board or install the save again.

## 1. Requirements

- A Nintendo Switch 2 with a compatible system version; the reference test used FW 23.0.1.
- A physical Civ 7 for Switch 1, version 1.0.0.
- ESP32-S3-DevKitC-1 N16R8: 16 MB flash and 8 MB PSRAM.
- A USB-C data cable.
- A microSD card the console is known to read. If exFAT is unconfirmed, start with FAT32.
- A Mac with Python 3.10+ and `esptool`.
- Your own `prod.keys`. Never download or publish somebody else's keys.

See the [reference](reference.md) for pinned versions and links.

## 2. Prepare the microSD

1. Back up the card's data.
2. Extract `kaiHEN-20261208.1.zip` to the microSD root while preserving its directory structure.
3. If needed, extract N Launcher, nx2-flow, and NS2xUSBDirect from their pinned ZIPs to the root as well.
4. Copy your own key file to:

   ```text
   /switch/prod.keys
   ```

5. Do not copy macOS metadata. Safely eject the card from the computer.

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

## 4. Install the persistent save through Civ 7

1. Insert the prepared microSD into the Switch 2.
2. Power the ESP32 through a Mac, charger, or power bank. **Do not connect the board to the Switch 2.**
3. Disable airplane mode on the console. Internet access is unnecessary.
4. Launch Civ 7 and open:

   ```text
   MULTIPLAYER → WIRELESS → CREATE GAME → HOST LOBBY
   ```

5. Wait for `N-Hole` to appear. This is the local ESP32 ↔ Switch 2 channel; the Mac does not need to join it.
6. Leave the lobby open and press **BOOT** on the ESP32 once.
7. Wait for `Install finished` / 100%. Do not power off the console while it is writing.
8. Restart Civ 7.
9. Choose **Load Game** and load:

   ```text
   XSTRIG.Civ7Save
   ```

10. Wait for `Autoloader finished` and `kaiHEN installation complete`.
11. Close Civ 7.

BOOT is unnecessary during normal subsequent launches: load the installed `XSTRIG.Civ7Save`.

## 5. Open hbmenu

1. Hold **R** before launching the chosen installed game.
2. Keep holding R until hbmenu appears.
3. If the game itself opens, close it and retry.
4. If the first launch only captured policy, repeat the launch with R.

For N Launcher Direct Loader, the title over which hbmenu is opened becomes the host process.

## 6. Ten-attempt error

If the screen displays:

```text
Stopped after 10 attempts; user storage access was not verified
```

and says `STATE IS SAFE TO RESTART`:

- do not force a full reboot;
- close and relaunch the game;
- preserve the same conditions: N-Hole available, airplane mode off, performance settings unchanged.

If the displayed state differs, stop and save the error text/photo.

Next: [exFAT and USB](storage-and-usb.md).
