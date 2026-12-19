# Troubleshooting and recovery

[README](../../README.en.md) · [Русский](../ru/troubleshooting.md)

## General principle

Record the state and error first. Do not start by reflashing the ESP32, formatting the card, updating every component, or repeatedly rebooting. Change only one variable at a time.

## Civ 7 cannot create a local room

**Check:** airplane mode must be off. Internet access is unnecessary, but local wireless functionality must be available.

**Do not:** connect the Mac to N-Hole or plug the ESP32 into the console.

## N-Hole does not appear

1. Check board power and the USB cable.
2. If flashing has just finished in no-reset mode, press RESET once.
3. If standard flashing completed successfully, allow the board to boot.
4. Do not perform a full reflash merely because the network is temporarily absent.

## Ten-attempt error

Message:

```text
Stopped after 10 attempts; user storage access was not verified
```

If the screen also says `STATE IS SAFE TO RESTART`, close and relaunch the game without forcing a full reboot. Preserve the same conditions: N-Hole available, airplane mode off, unchanged performance settings.

If the state message differs, stop and save the exact text/photo.

## Holding R opens the normal game

1. Close the game.
2. Hold R before launching again.
3. Keep holding R until hbmenu appears.
4. If the first launch only captured policy, repeat with R.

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

1. Confirm that NS2xUSBDirect is open and reports a connection.
2. Check the USB data cable.
3. Reconnect the cable or reopen USBDirect.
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

- the disk identifier is uncertain before formatting;
- donor save/restoration has not completed;
- the error differs from the documented one;
- an MTP file/object cannot be identified unambiguously;
- a procedure asks you to write system titles or modify system files without a verified reason.

Reference: [compatibility](compatibility.md) · [versions and sources](reference.md).
