# Compatibility and host/donor behavior

[README](../../README.en.md) · [Русский](../ru/compatibility.md)

## 1. What a host/donor is

A host/donor is neither an activation key nor a way to turn one game into another. The target game retains its own ARM64 code, data, SDK, and shaders. The host provides the process context:

- title type and system stack;
- 32/64-bit mode and address space;
- GPU Remote Memory;
- System Resource;
- main-thread stack, priority, and core;
- Service Access Control;
- in some LayeredFS configurations, the save context.

Consequently, one game may work under one host and crash under another. However, not every error is host-related: NSO compression, the loader, graphics fixes, and SDK versions also matter.

## 2. Direct Loader and LayeredFS

**Direct Loader** prepares modules and a virtual RomFS from the package and hands control to the game's code. The host is the title over which hbmenu was opened. Saves are redirected to a separate N Launcher SD folder.

**LayeredFS** launches an installed donor and substitutes the target game's ExeFS/RomFS. Signed permissions and identity cannot be rewritten arbitrarily. After playing, reopen the launcher to complete saving/donor restoration.

## 3. Comparing NPDM values correctly

NPDM contains declared ceilings, not strict launch minimums.

- Lower host Remote Memory increases the risk of failure under peak load but does not prove that launching is impossible.
- System Resource is a separate kernel-structure budget, not “extra texture RAM.”
- Zero System Resource is especially important for games requiring `MapPhysicalMemory`.
- Remote Memory and System Resource cannot be added together as one score.
- Service Access Control can constrain a game even when memory is sufficient.

NPDM format: [SwitchBrew](https://switchbrew.org/wiki/NPDM).

## 4. Declared resources of inspected NUP files

The values below were read from the `main.npdm` of specific packages. This is a preliminary resource check, not a compatibility certificate.

| Game | Type | Remote | SysRes | Stack | Launch status |
|---|---|---:|---:|---:|---|
| ELDEN RING Tarnished Edition 1.0.1 | Native SW2, 64-bit | 64 MB | 0 MB | 1024 KiB | **Verified: N Launcher + Hogwarts** |
| Zelda: Ocarina of Time | Native SW2, 64-bit | 96 MB | 48 MB | 1024 KiB | Split Fiction and MKW documented; not locally verified |
| Orbitals Deluxe Edition | Native SW2, 64-bit | 64 MB | 20 MB | 64 KiB | Working status documented, host unspecified; not locally verified |
| Persona 3 Reload | Native SW2, 64-bit | 64 MB | 80 MB | 64 KiB | No confirmed configuration |
| Resident Evil Requiem | Native SW2, 64-bit | 128 MB | 40 MB | 1024 KiB | No confirmed configuration |

Pokopia is documented as working in N Launcher 0.0.45 with **Mario Kart World**, including saving/loading, but no local launch was performed. Keep upstream validation separate from local verification.

## 5. Host-title comparison

| Host | Remote / SysRes | Status and conclusion |
|---|---:|---|
| Hogwarts Legacy SW2 Edition | 64 / 16 MB | Measured during a successful ELDEN RING launch; ceilings are lower than those declared by more demanding games |
| Mario Kart World | 192 / 64 MB | Documented strong native host; resource-suitable for several games, but not Persona's declared SysRes |
| Cyberpunk 2077 Ultimate Edition | 128 / 64 MB | Documented resource candidate; each game still requires compatibility testing |
| Final Fantasy VII Rebirth | 256 / 80 MB | High documented ceilings, but see the Game-Key Card warning below |
| Donkey Kong Bananza | 48 / 0 MB | Weak universal host: low Remote and zero SysRes |
| Pokémon Legends: Z-A SW2 Edition | Different Edition/legacy stack | Not a universal native host |
| Ocarina of Time | 96 / 48 MB in its own NPDM | A candidate for some games if the title itself is actually available as a host |

“Covers the resources” does not mean “compatible.” Game- and loader-specific errors can occur even with ideal numbers.

Sources: [N Launcher 0.0.45 compatibility](https://github.com/davidkalil10/n-launcher/blob/v0.0.45/docs/COMPATIBILITY.md), [nx2-flow measured host/NPDM table](https://github.com/Olmectron/nx2-flow/issues/5).

### Why FF7 Rebirth is not a practical recommendation for an offline console

FF7 Rebirth is distributed as a **Game-Key Card** and requires content download. Therefore, do not recommend it as an easy way to obtain a strong host for a console without server access. Resource ceilings do not remove this problem.

## 6. Testing a new game

1. Identify the type: native Switch 2, Switch 2 Edition, or Switch 1; 32/64-bit.
2. Check the supported route: Direct Loader or LayeredFS.
3. Compare Remote Memory, System Resource, and ACL when data is available.
4. Check for a version/Build-ID-specific fix.
5. Choose a documented host without manually changing memory.
6. Launch with Automatic memory and mods disabled.
7. Save the log and exact failure stage.
8. Test gameplay, saving, and reloading.
9. Change only one variable in the next test.

## 7. Reporting a result

Include:

```text
Game + package version
Title ID / Build ID (if known)
Frontend + version
Host
Direct Loader / LayeredFS
Memory profile
Mods / patches
Result: menu / gameplay / save / reload
Exact error or last log stage
```

Do not write “works” based only on a title screen. Do not write “works nowhere” based on one failed host.

Next: [versions, hashes, and sources](reference.md).
