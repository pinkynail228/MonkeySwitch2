# Saves, mods, and translations

[README](../../README.en.md) · [Русский](../ru/saves-and-mods.md)

## 1. Direct Loader saves

N Launcher Direct Loader redirects saves to a separate folder:

```text
/switch/n-launcher/<title-id>/save/
```

These saves are separate from native saves of installed games. Before changing the loader, host, version, or mods, copy the corresponding folder to a computer.

This is manual backup, not automatic synchronization with Nintendo Cloud or another console. Do not merge or overwrite saves from different versions without making a backup first.

### Closing a game correctly

1. Save using the game's normal interface.
2. Wait for writing to finish.
3. Press HOME and close the program.
4. For LayeredFS, perform the launcher restoration described below.

## 2. Switch 1 LayeredFS

With `Stand-in + SD saves: On`, saves are stored in:

```text
/switch/n-launcher/<title-id>/lfs-save/
```

The launcher also creates:

```text
/switch/n-launcher/<title-id>/lfs-save.bak
```

**After closing a Switch 1 LayeredFS game, open N Launcher again.** This is required to finish saving and restore the donor. Do not launch the donor directly until the procedure is complete.

For nx2-flow LayeredFS after a normal exit, reopen nx2-flow and wait for restoration. Do not play the donor or save in it before that.

**A separate nx2-flow crash/black-screen case:** the official procedure first requires launching the donor normally once with A, waiting until it displays something without playing or saving, closing it with HOME → X, then reopening it with R and starting nx2-flow for restoration. Do not apply this exception to N Launcher. See [troubleshooting](troubleshooting.md).

Do not enlarge or edit donor saves manually.

## 3. N Launcher mods

```text
/switch/n-launcher/<title-id>/mods/<ModName>/romfs/
/switch/n-launcher/<title-id>/mods/<ModName>/exefs/*.ips
/switch/n-launcher/<title-id>/mods/<ModName>/exefs/*.ips32
```

- `romfs` contains replacement resources, text, and other data files;
- `exefs/*.ips` and `*.ips32` are code patches tied to a version and module `Build ID` (you can inspect the `Build ID` in `/switch/n-launcher/logs/` launch logs or NSO metadata).

Individual mods are toggled on the highlighted title via **Y → Mods**; the language reported to Switch 2 (`.nup`) games independently of the console UI language can be overridden in **L → Game language (Switch 2)**.

## 4. nx2-flow mods and kaiHEN global LayeredFS

```text
/nx2-flow/<title-id>/modsets/<mod-name>/
/nx2-flow/<title-id>/exefs_patches/<patch-name>/<build-id>.ips
```

`kaiHEN 20261208.1` also includes a global LayeredFS for installed titles and cartridges at `/kaihen/contents/<folder-id>/romfs/` and `/kaihen/exefs_patches/<patch-name>/<build-id>.ips` (for Switch 2 and Switch 2 Edition titles, `folder-id` starts with `04...000`; `/kaihen/layeredfs/status.txt` shows the folder read on the last launch). Stick to the layout of one chosen launch path and never duplicate the same mod simultaneously in `/kaihen/contents/` and inside N Launcher / nx2-flow mod folders.

## 5. Installing a translation

1. Identify the exact Title ID, game version, and Build ID.
2. Back up the saves.
3. Verify that the translation targets this version and region.
4. Copy only the mod files, without macOS metadata.
5. Enable one mod and disable other IPS patches/modifications.
6. Launch with the previously verified host and Automatic memory.
7. Test more than the menu: new game/load, dialogue, saving, and relaunch.
8. After LayeredFS, reopen the launcher to restore the donor.

Do not apply an IPS patch from another version merely because the game name matches. Do not run unknown NRO files or executable “translation installers.”

## 6. If a mod breaks the launch

1. Disable only the newly added mod.
2. Return to the known configuration without changing host or memory.
3. Test the clean game.
4. If that fixes the issue, inspect the mod's Build ID, version, and `romfs`/`exefs` structure.
5. Do not delete saves or reinstall the entire toolchain because of one broken mod.

Next: [troubleshooting and recovery](troubleshooting.md).
