# Choosing host/donor games, system resources, and compatibility

[README](../../README.en.md) · [Русский](../ru/compatibility.md)

Once `kaiHEN` is running, launching backups requires an installed title or physical cartridge that supplies a process container (**host** in `Direct Loader`, or **donor** in `LayeredFS`). This guide explains why Switch 2 games and Switch 1 games require separate cartridges, how system resources work, and which cartridges actually make sense to buy for an offline console.

## 1. Why Switch 2 and Switch 1 games require different cartridges

A host/donor never turns one game into another: the target game executes its own ARM64 code, engine, shaders, and assets. However, the HOS kernel loader verifies the cryptographic `ACID/ACI0` signature inside a process's `main.npdm`, so a homebrew loader cannot conjure a process from thin air — the game runs inside the container of a title actually present on the console.

On the Switch 2, the operating system strictly separates two process classes:

| Game class | Program ID and formats | Launch route | Why a cartridge from the other class fails |
|---|---|---|---|
| **Native Switch 2 games** (and native Switch 2 Edition builds) | `0400...` (`.nup`) | `N Launcher → Direct Loader` (the host is the title over which you held **R** to open hbmenu) | Receives ~`9.1 GB` of total RAM, the Switch 2 graphics stack (`GPU Remote Memory`), and `System Resource`. A Switch 1 cartridge (`0100...`) cannot host a Switch 2 game: it only gets a Switch 1 memory budget and the legacy `nvdrv` stack. |
| **Switch 1 games** (backward-compatibility mode) | `0100...` (`.nsp`, `.xci`, `.nsz`, `01...` `.nup`) | `LayeredFS` (substituting files over an actually available Switch 1 title) | Requires a genuine `0100...` Switch 1 donor. Native Switch 2 cartridges (*Mario Kart World*, *Cyberpunk 2077*, *Donkey Kong Bananza*) and `0400...` Switch 2 Edition binaries (*Hogwarts Legacy SW2 Edition*) cannot replace a Switch 1 donor. |

**Practical takeaway for an offline console:** aside from your *Civilization VII 1.0.0* entrypoint cartridge (which should be kept clean solely for booting `kaiHEN`), covering both libraries requires **two separate physical cartridges**:

1. One full-data **Switch 2** physical cartridge (**not a `Game-Key Card`**) as your universal **host** for `Direct Loader`.
2. One pure 64-bit **Switch 1** physical cartridge (**without a `Switch 2 Edition`**) as your universal **donor** for `LayeredFS`.

## 2. How host system resources work (NPDM)

Container limits come from the host title's signed `main.npdm` (format specification: [SwitchBrew NPDM](https://switchbrew.org/wiki/NPDM)):

| Parameter | Practical role | Common mistake when picking a donor |
|---|---|---|
| **Total process RAM** | Native `0400...` Switch 2 hosts provide ~`9100 MB` (the loader exposes ~`8192–8992 MB` to the game); `0100...` titles get a Switch 1 budget. | Trying to compensate for missing GPU memory or `System Resource` by manually raising `Game memory` in loader options — they are separate pools, and over-reporting can starve the loader itself. |
| **GPU Remote Memory** (`0x10`) | Memory (`48–256 MB`) reserved by the graphics server on behalf of the process. | Treating an `NPDM` number as a hard minimum: it is a **declared ceiling**. A game declaring `96 MB` may run on a `64 MB` host in light scenes, yet crash under peak load or a strict startup pool check. |
| **System Resource** (`0x14`) | Separate kernel-structure budget (`0–80 MB`) for page tables, `KMemoryBlock` objects, and dynamic `MapPhysicalMemory`. It is **not** “extra texture RAM.” | Adding `Remote + SysRes` together as one score, or picking a host with **`SysRes = 0 MB`** (*DK Bananza*, *Pokémon Sword*): zero completely blocks `MapPhysicalMemory` for games needing dynamic mapping. |
| **Bitness, `address space`, and `Service ACL`** | `64-bit` vs `32-bit` mode, address-space layout, and the signed list of allowed system services (`ACI0`). | The `standin` module safely stubs network/online rejections (`0x1015`), but cannot grant a missing hardware service (such as specific Bluetooth `btm:u` access) or a legacy 2017 `36-bit` `aspace`. |
| **Physical medium (`Full Card` vs `Game-Key Card`)** | A true cartridge carries the full binary and data from the factory; `Game-Key Card` and `Code in a Box` releases carry only a license and require an internet download. | Buying a sealed `Game-Key Card` (*FF7 Rebirth*, *Hogwarts Legacy SW2*, *Split Fiction*) for an offline console because of high `NPDM` numbers — without Nintendo servers it cannot be installed or launched. |

## 3. What to buy: Switch 2 cartridges (Host for Direct Loader)

| Switch 2 host | Physical edition for offline use | Remote / SysRes | Confirmed / documented working on this host (N Launcher 0.0.45) | Buying verdict |
|---|---|---:|---|---|
| **Mario Kart World** | **Full physical cartridge** (complete game on card) | **192 / 64 MB** | Broadest documented list: *Pokopia*, *Zelda: Ocarina of Time*, *ELDEN RING 1.0.1*, *Cyberpunk 2077* (`LZ4B`), *Stellar Blade*, *Kirby Air Riders*, *Kirby and the Forgotten Land SW2*, *Star Fox*, *Yoshi*, *DK Bananza*, *Fast Fusion*, *Mario Wonder* | **#1 buy for an offline console:** works out of the box with no internet and covers nearly everything. Falls short of declared ceilings only for hosting an *MKW* dump itself or *Persona 3 Reload*'s `80 MB SysRes`. |
| **Cyberpunk 2077: Ultimate Edition** | **Full 64 GB physical cartridge** (complete game on card) | **128 / 64 MB** | Documented for *ELDEN RING 1.0.1*; covers declared resource ceilings up to `128 / 64 MB` (*Ocarina of Time*, *Orbitals*, *Resident Evil Requiem*) | **#2 buy (strong offline alternative):** runs straight from the cartridge offline, though its `Remote Memory` ceiling is lower than *Mario Kart World* (`128` vs `192 MB`). |
| **Zelda: Ocarina of Time** *(SW2)* | When actually installed / available as a host title | **96 / 48 MB** | Upstream documents *Hogwarts Legacy SW2*, *Resident Evil 7*, *Resident Evil Village*, *Stellar Blade* (plus *MKW* reports, even though *MKW* declares `192 / 64 MB`) | **Solid mid-tier host** if already available on the console; less headroom than *MKW* or *Cyberpunk* for `128–192 / 64 MB` titles. |
| **Split Fiction** | **`Code in a Box` / `Game-Key Card`** (~71 GB download) | Not locally measured | Broad upstream list (*Ocarina of Time*, *RE4*, *Witcher 3*, *Hyrule Warriors*, *PRAGMATA*, *Drag x Drive*, *Kirby Air Riders*, *Star Fox*, *Mario Tennis*; *Yoshi* renders a red screen on it) | Strong host **only if already downloaded beforehand**; useless to buy sealed for an air-gapped console. |
| **Hogwarts Legacy (SW2 Edition)** | **`Game-Key Card`** (requires internet download) | **64 / 16 MB** *(measured)* | **Locally verified** on the reference console for *ELDEN RING 1.0.1*; also documented upstream for *Cyberpunk 2077* (`LZ4B`) | Works for low-`SysRes` titles **only if already installed on the console**. Do not buy new for offline use (`Game-Key Card` + low `64 / 16 MB` ceilings). |
| **Final Fantasy VII Rebirth** | **`Game-Key Card`** (requires internet download) | **256 / 80 MB** | Documented upstream for hosting a *Mario Kart World* NUP; only listed host covering *Persona 3 Reload*'s `80 MB SysRes` ceiling | **Do not buy for an offline console:** an un-downloaded `Game-Key Card` cannot act as a host offline. |
| **Donkey Kong Bananza** | Full physical cartridge | **48 / 0 MB** | Low `Remote` (`48 MB`) and **`SysRes = 0 MB`** block titles requiring dynamic `MapPhysicalMemory` or larger graphics pools | **Do not buy as a host:** weak resource container despite being a flagship first-party cartridge. |

Measurement and report sources: [N Launcher 0.0.45 compatibility](https://github.com/davidkalil10/n-launcher/blob/v0.0.45/docs/COMPATIBILITY.md), [nx2-flow measured host/NPDM table](https://github.com/Olmectron/nx2-flow/issues/5).

## 4. What to buy: Switch 1 cartridges (Donor for LayeredFS) and Pokémon blocks

> [!CAUTION]
> **DO NOT USE OR BUY THESE AS A SWITCH 1 DONOR:**
> - 🔴 **Pokémon Legends: Z-A** and **Pokémon HOME** — **permanently hard-blocked in `N Launcher` code** (`always_blocked_donors`); no setting overrides this.
> - 🔴 **Civilization VII**, **SmileBASIC 4**, **Seedsow Lullaby** — **protected exploit entrypoints** (`exploit_donors`); never use your *Civ 7* entrypoint cartridge as a game donor or you risk corrupting the exploit save.

`N Launcher 0.0.45` (`src/lfs/lfs_donor.h`) enforces explicit Switch 1 donor filtering rules. Use the color indicators below so **prohibited** releases are never confused with **recommended** pure Switch 1 cartridges:

| Cartridge / group (Switch 1) | Status in `N Launcher 0.0.45` | Resources and traits | What works / why it is blocked | Buying verdict |
|---|---|---|---|---|
| 🔴 **FORBIDDEN:** **Pokémon Legends: Z-A** and **Pokémon HOME** | ⛔ **Hard-blocked always (`always_blocked_donors`)** | Hybrid S2E stack (`0400ca40208c8000`) / cloud utility | Permanently excluded in `N Launcher` code (`lfs_donor.h`) regardless of settings: `Pokémon Legends: Z-A`'s `Switch 2 Edition` uses a distinct `0400...` program ID that breaks pure `0100...` Switch 1 donor substitution, and `Pokémon HOME` is not a playable game container. | 🔴 **DO NOT BUY.** Stick strictly to pure Switch 1 releases without an embedded Switch 2 Edition. |
| 🔴 **DO NOT USE:** **Civilization VII**, **SmileBASIC 4**, **Seedsow Lullaby** | ⛔ **Protected from auto-pick (`exploit_donors`)** | Exploit entrypoints | Excluded from automatic selection in `N Launcher` and `nx2-flow` so `LayeredFS` cannot accidentally disturb an exploit save. Manual selection in N Launcher requires `L → Manual exploit donor (SW1): Allowed (risk!)`. | 🔴 **KEEP OFF GAMES** — reserve your *Civ 7* entrypoint cartridge solely for booting `kaiHEN`. |
| 🟢 **Pokémon Legends: Arceus** *(pure Switch 1 cartridge)* | ✅ **Allowed and recommended upstream** | **64-bit, `16 MB SysRes`** | Primary validated Switch 1 donor across upstream `COMPATIBILITY.md`: *Zelda: BotW*, *Zelda: TotK*, *Echoes of Wisdom*, *Pokémon Scarlet*, *Brilliant Diamond*, *Scott Pilgrim EX*, *Another Eden Begins*. | 🟢 **Top Switch 1 donor cartridge to buy** for 64-bit Switch 1 games. |
| 🟢 **The Legend of Zelda: Breath of the Wild** *(pure Switch 1 cartridge without an installed S2E upgrade)* | ✅ **Allowed** | **64-bit** | Validated upstream for *Super Mario Odyssey* and *FINAL FANTASY X/X-2 HD Remaster (+ 9.9 GB X-2 Pack DLC)*. | 🟢 **Strong universal Switch 1 donor** (provided its Switch 2 Edition upgrade package is not installed on the console). |
| 🟡 **Pokémon Sword** *(Switch 1 cartridge)* | ⚠️ **Allowed, but resource-limited** | **64-bit, `0 MB SysRes`** | Runs light `0 MB SysRes` titles (*Zelda: Link's Awakening*, *Kynseed*, *Super Mario Party*), but fails titles needing `16 MB SysRes` or special `bt` permissions (*Let's Go, Pikachu!*). | 🟡 Usable if you already own it, but **inferior to *Arceus* or *BotW*** as a dedicated purchase because `SysRes = 0 MB`. |
| 🟡 **32-bit Switch 1 cartridges** *(e.g., Mario Kart 8 Deluxe)* | ⚠️ **Allowed (niche use)** | **32-bit** (or `kaiHEN 20261201+` bitness swap) | Legacy 32-bit games (*New Super Mario Bros. U Deluxe*) cannot use Direct Loader and require a 32-bit LayeredFS context. | 🟡 Worth keeping only if you specifically target 32-bit Switch 1 titles. |

## 5. Quick Switch 2 game compatibility and resource matrix

The table below combines locally inspected `main.npdm` headers with key reference titles from `N Launcher 0.0.45` documentation. Treat it as a practical routing matrix, not a blanket guarantee across package revisions:

| Switch 2 game | Declared Remote / SysRes | Working host (status) | Why / launch notes |
|---|---:|---|---|
| **ELDEN RING Tarnished Edition 1.0.1** | `64 / 0 MB` (`1024 KiB` stack) | **Locally verified:** *Hogwarts Legacy SW2*; upstream also *Mario Kart World*, *Cyberpunk 2077* | `0 MB SysRes` and `64 MB Remote` fit even inside *Hogwarts* (`64/16`); `N Launcher 0.0.45` automatically applies its built-in graphics-init fix to the matching `Build ID`. |
| **The Legend of Zelda: Ocarina of Time** | `96 / 48 MB` (`1024 KiB` stack) | **Documented upstream:** *Mario Kart World* (`192/64`), *Split Fiction* (not locally verified) | Needs non-zero `SysRes` (`48 MB`) and `ZBIC` NSO segment decoding; *Hogwarts* (`64/16`) and *DK Bananza* (`48/0`) sit below its declared ceilings. |
| **Pokopia** | Not locally measured | **Documented upstream:** *Mario Kart World* (including save/reload; not locally verified) | Reference `Automatic memory` validation title in `N Launcher 0.0.45`. |
| **Cyberpunk 2077: Ultimate Edition** | Requires host `≥ 128 / 64 MB` | **Documented upstream:** *Mario Kart World* (and *Hogwarts* reports) only when repacked as **`LZ4B` / uncompressed** `.nup` | A standard `Zstd` `.nup` exhausts RAM during `NVN` init; requires an `LZ4B` NUP plus a strong host such as *Mario Kart World*. |
| **Stellar Blade**, **Resident Evil 7**, **Resident Evil Village** | Not locally measured | **Documented upstream:** *Mario Kart World* and/or *Zelda: Ocarina of Time* | Confirmed working in `N Launcher 0.0.42+` with `Automatic memory`. |
| **Mario Kart World** *(launched from NUP)* | Requires host `≥ 192 / 64 MB` | **Documented upstream:** *FF7 Rebirth* (`256/80`) and *Zelda: Ocarina of Time* | Crashes on `48–64 MB` hosts and *FF7 Remake*; also relies on the loader's built-in `AllocateMemoryBlock` heap hook. |
| **Orbitals Deluxe Edition** | `64 / 20 MB` (`64 KiB` stack) | **Documented upstream:** working gameplay and saves (specific host unspecified; not locally verified) | Declared `NPDM` ceilings fit cleanly inside *Mario Kart World* (`192/64`), *Cyberpunk* (`128/64`), and *Ocarina of Time* (`96/48`). |
| **Resident Evil Requiem** | `128 / 40 MB` (`1024 KiB` stack) | No confirmed configuration yet | By `NPDM` ceilings, the primary test candidates are *Mario Kart World* (`192/64`) and *Cyberpunk 2077* (`128/64`). |
| **Persona 3 Reload** | `64 / 80 MB` (`64 KiB` stack) | No confirmed configuration yet | Unusually high declared `SysRes = 80 MB` exceeds *MKW* and *Cyberpunk* (`64 MB`); whether real usage stays lower requires a clean test. |
| **Xenoblade Chronicles: DE (SW2 Edition)** | Hybrid `0400...` + `nvdrv`, `96 MB SysRes` | **Documented not working** in `0.0.45` | Hybrid architecture requests the Switch 1 `nvdrv` driver (refused on Switch 2 hosts and hangs/closes on `16 MB SysRes` Switch 1 donors). Classic example where buying another donor will not fix a runtime limitation. |

## 6. Direct Loader vs LayeredFS in daily operation

- **Direct Loader (`N Launcher`, native `.nup`):** leaves the installed host title's files and saves untouched, does not install the `.nup` to NAND, and isolates saves under `/switch/n-launcher/<title-id>/save/`. Save normally in-game and exit via `HOME → Close`.
- **LayeredFS (`N Launcher` / `nx2-flow`, Switch 1 games):** temporarily substitutes `ExeFS`/`RomFS` over the chosen Switch 1 donor. **Always reopen the same launcher immediately after closing any LayeredFS game** before starting the donor cartridge directly, so save extraction and donor cleanup finish cleanly.

## 7. Testing a new game

1. Identify the game class: native Switch 2 (`0400...`), hybrid Switch 2 Edition, or Switch 1 (`0100...`, 32/64-bit).
2. Pick the matching route: `Direct Loader` + Switch 2 host, or `LayeredFS` + an allowed Switch 1 donor.
3. Compare `Remote Memory`, `System Resource` (especially `0` vs `> 0`), and `ACL` services when `main.npdm` is available.
4. Check the `N Launcher` compatibility list for package-format requirements (such as `LZ4B`) or `Build ID`-specific fixes.
5. Test first with a strong documented host (such as *Mario Kart World* for SW2, or *Pokémon Legends: Arceus* / *BotW* for SW1), `Automatic memory`, and mods disabled.
6. Save the launch log (`/switch/n-launcher/logs/`) and exact failure stage if it crashes.
7. Verify real gameplay, saving, and reloading — not just the title screen.
8. Change strictly one variable at a time in follow-up attempts.

## 8. Reporting a result

Include in a GitHub Issue (`Compatibility report`):

```text
Game + package version
Title ID / Build ID (if known)
Frontend + version
Host / Donor + medium (cartridge / installed title)
Direct Loader / LayeredFS
Memory profile (Automatic / manual)
Mods / patches
Result: menu / gameplay / save / reload / donor restored
Exact error or last log stage
```

Never report “works” based solely on a title screen, and never conclude “broken everywhere” from a single weak host.

Next: [launching games](games.md) · [versions, hashes, and sources](reference.md).
