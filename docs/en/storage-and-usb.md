# exFAT and USB file transfers

[README](../../README.en.md) · [Русский](../ru/storage-and-usb.md)

## 1. exFAT: diagnose first

exFAT support was already present on the reference Switch 2 running FW 23.0.1:

```text
has_exfat=1
0x040000000000081b present
0x0400000000000819 (FAT32) present
```

Therefore, the installation mode of `nx2-exfat-installer` was not run. Preparing and validating a payload is not equivalent to testing its installation on a console.

For another console:

1. Obtain read-only exFAT support diagnostics: in `NX2 Local Updater AIO 1.0.1`, launching `nx2-exfat-installer.nro` from hbmenu immediately prints `has_exfat`, `0x040000000000081b`, and `0x0400000000000819` on screen (and logs them to `/nx2_exfat_installer.log`) without modifying the system. Exit immediately with **`+`** **without pressing `A` or `X`**.
2. If `has_exfat=1` and the corresponding components are present, the installer is unnecessary.
3. If exFAT is absent on a stock 22.x system, first use the separately documented [update route to 23.0.1](firmware-update.md). An upstream installation mode exists in `nx2-exfat-installer.nro` for kaiHEN, but its use was not verified here. Do not treat a prepared minimal payload as a universal tested recipe.
4. Before formatting, prepare a backup and a FAT32 rollback path.

## 2. Formatting a card on macOS

> Use a **microSD Express card only** on the Switch 2 — never use regular (UHS-I / non-Express) microSD cards due to high brick risk. This operation destroys data on the selected partition: never reuse a disk identifier from a previous session, screenshot, or somebody else's guide.

1. Fully power off the Switch 2 and connect the card to the Mac.
2. Copy the working files to a temporary backup while excluding macOS metadata. A ready-made exclude list is provided at [`tools/sd-sync-excludes.txt`](../../tools/sd-sync-excludes.txt):

   ```bash
   rsync -av --exclude-from="tools/sd-sync-excludes.txt" "/path/to/sd-root/" "/path/to/sd-backup/"
   ```

3. Verify the copy by paths, sizes, and SHA-256 hashes.
4. Identify the external disk again:

   ```bash
   diskutil list external physical
   diskutil info /dev/diskXsY
   ```

5. Confirm from its size, name, type, and mount point that `diskXsY` is the microSD partition.
6. Only then run the following with the actually confirmed identifier:

   ```bash
   diskutil unmount /dev/diskXsY
   diskutil eraseVolume ExFAT SWITCH2 /dev/diskXsY
   ```

7. Restore the working files with the same `--exclude-from="tools/sd-sync-excludes.txt"`, clean any `._*` AppleDouble files (`dot_clean -m "/path/to/sd-root"`), and verify the result.
8. Safely eject the **whole physical disk**, not only the partition:

   ```bash
   diskutil eject /dev/diskX
   ```

9. Insert the card into the powered-off console and verify card detection, kaiHEN, and hbmenu.

Do not delete the backup until this verification succeeds.

### Rollback

If the card is unreadable, fully power off the console, reconfirm the identifier on the Mac, format the card as FAT32, and restore the verified copy. Do not continue installing games on top of an unstable filesystem.

## 3. Install NS2xUSBDirect

Extract the pinned ZIP so the resulting path is:

```text
/switch/NS2xUSBDirect/NS2xUSBDirect.nro
```

Version **0.6.1-RC1** should appear on the console. This is a prerelease; do not describe it as stable.

## 4. Connection

1. Open hbmenu by holding R.
2. Launch NS2xUSBDirect.
3. Connect the Switch 2 to the Mac with a USB data cable.
4. Wait for `Connected`; the reference configuration also displayed `SuperSpeed USB connection`.
5. Do not close the application, remove the card, or power off the console during a transfer.

Install `libmtp` utilities on the Mac (`brew install libmtp`). `OpenMTP` may be installed as a GUI, but the reproducible primary method is the CLI. Before running `mtp-*` commands, close `OpenMTP`, `Android File Transfer`, `Photos`, and `Image Capture`: macOS claims a USB MTP interface exclusively per process.

```bash
LANG=en_US.UTF-8 mtp-detect
LANG=en_US.UTF-8 mtp-folders
LANG=en_US.UTF-8 mtp-files
```

If the device does not appear, reconnect the cable or reopen USBDirect. Do not reflash the ESP32 or reboot the console as the first response.

## 5. libmtp commands

```bash
LANG=en_US.UTF-8 mtp-newfolder "NAME" PARENT_ID 0
LANG=en_US.UTF-8 mtp-sendfile "/absolute/local/file" "/absolute/remote/folder"
LANG=en_US.UTF-8 mtp-getfile FILE_ID "/absolute/local/destination"
LANG=en_US.UTF-8 mtp-delfile -n OBJECT_ID
```

Important:

- A remote path starts with `/`.
- The second `mtp-sendfile` argument is a **folder**, not a future filename. The name comes from the local file.
- After creating/deleting objects, refresh `mtp-folders` or `mtp-files`: old IDs may be invalid.
- Before deletion, match OBJECT_ID to the exact path and name. Do not mass-delete using an old listing.
- To cancel a transfer on the Switch, press **Y**, then wait for the partial file to be cleaned up and USB to reconnect.

Example:

```bash
LANG=en_US.UTF-8 mtp-sendfile "/path/to/game.nup" "/nx2-flow/games"
LANG=en_US.UTF-8 mtp-files
```

## 6. Verifying a transfer

For large games:

- verify the exact path;
- check for duplicates;
- compare the exact byte size;
- do not download tens of gigabytes back merely for SHA-256.

For small critical NRO files, a round trip is reasonable: download using a fresh FILE_ID and compare SHA-256 with the source.

When planning free card space, account for N Launcher unpacking compressed RomFS entries > 64 MiB on first launch into `/switch/n-launcher/content/` (up to 1 GiB chunks): leave substantial headroom beyond the raw `.nup` size. Deleting a `.nup` from `/nx2-flow/games/` over MTP does not automatically remove its cached data under `/switch/n-launcher/content/`.

A file visible in the menu does not prove that it launches correctly. Launch, save, and reload must be tested separately.

Next: [choosing host/donor games and compatibility](compatibility.md) · [launching games](games.md).
