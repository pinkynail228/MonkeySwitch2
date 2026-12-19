# Launching games: N Launcher and nx2-flow

[README](../../README.en.md) · [Русский](../ru/games.md)

Use only your own files and dumps. This repository contains no games, keys, or sources for obtaining them.

## 1. microSD layout

```text
/switch/prod.keys
/switch/n-launcher/n-launcher.nro
/switch/nx2-flow/nx2-flow.nro
/switch/nx2-flow/nx2-game.nro
/nx2-flow/standin.nso
/nx2-flow/games/
```

`/nx2-flow/games/` serves as a shared library. N Launcher can read NUP files from this folder, so switching frontends does not require moving files.

## 2. Select the library in N Launcher

1. Open hbmenu over the chosen host title by holding R.
2. Open N Launcher.
3. Press **− → Folder**.
4. Select:

   ```text
   /nx2-flow/games/
   ```

5. If the list does not update, use **X → Refresh**.

## 3. Native Switch 2 NUP files

Initial configuration:

```text
N Launcher → Direct Loader → Automatic memory
```

- The host is the installed title over which hbmenu was opened.
- Do not change memory manually without a specific reason.
- Do not enable random patches.
- A title screen is not a complete success test: verify gameplay, saving, and reloading.

Direct Loader does not install the game as a system title. It prepares code and a virtual RomFS from the NUP and hands control to the game's own ARM64 code.

### Verified example

```text
ELDEN RING Tarnished Edition 1.0.1
Host: Hogwarts Legacy SW2 Edition
Loader: N Launcher 0.0.45 Direct Loader
Memory: Automatic
```

The built-in graphics-init fix was applied automatically to a specific Build ID. Do not extract it and manually apply it to another game version.

To finish: save normally, wait for writing to finish, then choose **HOME → Close**.

## 4. Choosing a host/donor

The host provides the process context: bitness, address space, GPU Remote Memory, System Resource, main-thread parameters, and available system services. It does not turn one game into another or replace the target game's code.

NPDM values are declared ceilings, not strict minimum requirements. A lower host ceiling increases risk but does not prove that a launch is impossible. A zero System Resource value on the host is especially important for games requiring `MapPhysicalMemory`.

See [compatibility](compatibility.md) for details and tables.

## 5. nx2-flow

nx2-flow 0.8.2 can use the same `/nx2-flow/games/` folder. However, its runtime, LayeredFS behavior, fixes, memory handling, and donor restoration differ from N Launcher.

- Do not automatically transfer a launch result from one frontend to another.
- Do not change frontend, host, and memory simultaneously.
- After LayeredFS, reopen the corresponding launcher to finish saving and restore the donor.

## 6. Switch 1 games

N Launcher 0.0.45 supports Switch 1 **NSP/XCI/NSZ and `01...` NUP through LayeredFS**, not Direct Loader.

- NSP/XCI/NSZ requires `/switch/prod.keys`.
- Keys are not required for the `01...` NUP path.
- A compatible, actually available Switch 1 donor is required.
- Civ 7 and other entrypoint titles are excluded from automatic selection; manual use requires enabling `Manual exploit donor (SW1)`. Pokémon Z-A and Pokémon HOME are always blocked as donors, regardless of settings.
- Native MKW, Bananza, and Hogwarts do not automatically replace a Switch 1 donor.

Do not assume every old game will run on FW 23.0.1. Bitness, address space, services, NPDM kernel/SDK version, and NCA key generation all matter.

## 7. Updates

A base game without an update is allowed, but compatibility may have been tested with a specific updated version.

Documented update paths:

- external NSP/NSZ updates;
- BKTR updates;
- an update embedded in XCI.

When troubleshooting, record the base and update versions first. Do not apply multiple updates/variants simultaneously.

## 8. DLC

DLC is experimentally supported from SD without console installation:

```text
/switch/n-launcher/<title-id>/aoc/<index>/
```

N Launcher 0.0.45 limitations:

- NSZ/NCZ DLC is unsupported;
- DLC with a BKTR data patch is unsupported;
- the current DLC stand-in is not intended for 32-bit games;
- a documented example is FFX/X-2 with the 9.9 GB X-2 Pack.

## 9. Networking

Do not rely on Nintendo services or online features. Individual services may be stubbed, so related functionality may not work. The local entry point needs no internet access, but airplane mode must be off.

Next: [saves, mods, and translations](saves-and-mods.md).
