# Troubleshooting and recovery

[README](../../README.en.md) · [Русский](../ru/troubleshooting.md)

## General principle

Record the state and error first. Do not start by reflashing the ESP32, formatting the card, updating every component, or repeatedly rebooting. Change only one variable at a time.

## Civ 7 cannot create a local room

**Check:** airplane mode must be off. Internet access is unnecessary, but local wireless functionality must be available.

**Do not:** plug the ESP32 into the console. The Mac does not need to join N-Hole; when using this mode, the console itself joins the open Wi-Fi network.

## N-Hole does not appear

Look for `N-Hole` in the open Wi-Fi network list, not among Civ 7 rooms.

1. Check board power and the USB cable (when flashing or inspecting via `esptool` on a Mac, the cable must plug into the **`USB`** port on the ESP32-S3-DevKitC-1, not `UART`/`COM`).
2. According to the official troubleshooting guide, missing N-Hole usually means the board remained in download mode: press RESET once.
3. If flashing has just finished in no-reset mode, also press RESET once.
4. On the Switch 2, open `System Settings → Internet` and select `N-Hole`; no password is required.
5. Do not perform a full reflash merely because the network is temporarily absent.

If the network disappears **after** a short BOOT press during installation, this is expected: the board leaves N-Hole and joins the lobby. Do not press BOOT again in the middle of installation.

## BOOT was pressed, but installation does not start

1. Confirm that Civ 7 is specifically at `MULTIPLAYER → WIRELESS → CREATE GAME → HOST LOBBY`.
2. If you used N-Hole for the offline connectivity check, confirm that the console was connected to it **before** BOOT. That connection does not replace an open lobby.
3. Leave the lobby open and tap BOOT once briefly; do not hold the button.
4. Wait for `Install finished`. N-Hole disappearing after BOOT is expected.
5. Do not press BOOT repeatedly or reflash before recording the actual installation state.

## Ten-attempt error and safety states

Possible message:

```text
Stopped after 10 attempts; user storage access was not verified
```

Do not close the game or reboot while the exploit is running. Read the final state:

- `STATE IS SAFE TO RESTART`: no dirty cache entry remains, but before another attempt the official guidance recommends a hard reboot as the lowest-risk exit and the way to obtain a fresh heap — hold Power for approximately 15 seconds. Do not press BOOT again.
- `STATE IS UNSAFE`: do not close the game or perform a normal shutdown; hard-reboot immediately by holding Power for approximately 15 seconds.
- `STATE IS UNKNOWN`, a crash, or an unknown state: assume the worst, hard-reboot for approximately 15 seconds, and do not retry before rebooting.

This is a brief checklist, not a complete description of the risks. Read the official [BRICK_RISKS.md](https://github.com/SeanHeuc/Civ-Autoloader/blob/main/BRICK_RISKS.md).

## nx2-flow LayeredFS crash or black screen

This is an nx2-flow-specific procedure, not an N Launcher procedure:

1. Close the error or stuck title with HOME → X.
2. Launch the donor normally once with **A**, without R. Wait until it displays something, but do not play or save.
3. Close the donor with HOME → X.
4. Launch the donor while holding **R**, open hbmenu, then start nx2-flow.
5. Wait for files, mods, and saves to be restored. Check `/nx2-flow/layered-restore.txt` and `/nx2-flow/<title-id>/layered-log.txt`.
6. If not everything was restored, do not launch another LayeredFS game; reopen nx2-flow and resolve the reported cause.

After a normal exit without a crash, no preliminary donor launch is needed: simply reopen nx2-flow for restoration. N Launcher has a different rule: reopen N Launcher first and **do not launch the donor directly**.

## Holding R opens the normal game

1. Close the opened game.
2. Hold **R** before launching again and keep holding it until hbmenu appears.
3. If this was the title's first launch after booting kaiHEN, that behavior is expected: kaiHEN first reads and caches the title's `NPDM` (policy), letting the game start normally once, and intercepts the second **R** launch into hbmenu.

Do not change the entry point or component versions at the same time.

## A game crashes after the title screen or during initialization

Identify the stage:

```text
preflight → package selection → decompression → handoff
→ module mapping → graphics init → gameplay
```

Record:

- package name and exact version;
- Title ID and Build ID, if known;
- frontend and version;
- host;
- Direct Loader or LayeredFS;
- Automatic or manual memory settings;
- active mods and patches;
- exact error text and the last completed log stage.

Do not automatically conclude that the donor is bad. The issue may involve NSO compression, the loader, SDK, graphics fix, or a specific game version.

First return to Automatic memory, disable mods, and use a documented host. If you change the host, leave everything else unchanged.

## The MTP device is not detected

1. Close macOS applications that claim the USB MTP interface exclusively (`OpenMTP`, `Android File Transfer`, `Photos`, `Image Capture`).
2. Confirm that NS2xUSBDirect is open on the console and reports `Connected`.
3. Check the USB data cable, reconnect the cable, or reopen USBDirect.
4. Retry:

   ```bash
   LANG=en_US.UTF-8 mtp-detect
   ```

Do not reflash the ESP32: it plays no part in USB transfers between the console and Mac.

## MTP cannot find a folder/file or targets the wrong object

Stop. Refresh the listings:

```bash
LANG=en_US.UTF-8 mtp-folders
LANG=en_US.UTF-8 mtp-files
```

Match the fresh ID to the full path, name, and size. Do not reuse old IDs after creating/deleting objects.

## A transfer was interrupted

1. Wait for the operation to finish or cancel it with Y on the Switch.
2. Wait for the partial file to be cleaned up and USB to reconnect.
3. Obtain a fresh file listing.
4. Delete a partial object only after confirming its exact path and ID.
5. Repeat the transfer and compare the exact size.

A visible filename alone does not prove that the file is complete.

## The exFAT card is unreadable after formatting

1. Stop writing to the card.
2. Fully power off the console.
3. Connect the card to the Mac and reconfirm the device identifier.
4. Format it as FAT32 and restore the verified backup.
5. Test kaiHEN and hbmenu.

If no initial exFAT diagnostics were obtained, record that fact in the report: the cause may be system support rather than the card itself.

## A translation or mod breaks a game

Disable the added mod and return to the known configuration. Do not delete saves, change the host, or reinstall kaiHEN. Check the Build ID, version, `romfs`/`exefs` structure, and conflicts with other patches.

## When to stop completely

- a counterfeit or failing microSD card showing I/O errors, or trying to use a flashcart (`MIG Switch`) instead of an original Civ 7 cartridge;
- the disk identifier is uncertain before formatting;
- donor save/restoration has not completed;
- the error differs from the documented one;
- an MTP file/object cannot be identified unambiguously;
- a procedure asks you to write system titles or modify system files without a verified reason.

Reference: [compatibility](compatibility.md) · [versions and sources](reference.md).
