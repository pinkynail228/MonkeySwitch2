# Agent and contributor rules

## Scope

This repository contains public documentation only. It must remain useful without access to any private machine, local report, console keys, or game files.

`README.md` and `docs/ru/` are the Russian documentation. `README.en.md` and `docs/en/` are the English documentation. Keep their structure and factual content synchronized.

## Non-negotiable rules

1. Never commit `prod.keys`, `*.keys`, `keys.bin`, console secrets, personal paths, account names, or local logs containing them.
2. Do not add piracy links, key sources, or instructions for obtaining illegal content.
3. Do not turn an observed result into a guarantee. Use **Verified**, **Documented**, and **Experimental** accurately.
4. The pinned reference stack is Civ-Autoloader 1.6.1 beta, kaiHEN 20261208.1, N Launcher 0.0.45, nx2-flow 0.8.2, NS2xUSBDirect 0.6.1-RC1, and NX2 Local Updater AIO 1.0.1 snapshot `0faac516`. Do not silently replace these versions.
5. exFAT support was already present on the reference console. The exFAT installer was prepared but **not run**. Never describe it as a tested installation procedure.
6. Do not tell the user to reflash ESP32, erase storage, format a card, or reboot repeatedly as a generic troubleshooting step.
7. Historical numerical disk identifiers must never become copy-paste commands for a new operation; always use placeholders in examples.
8. ESP32 does not plug into the Switch 2. `N-Hole` is the board's open idle-mode Wi-Fi access point, not a Civ 7 room. The console may connect to it; the Mac does not need to. BOOT is a short single press for initial installation, not a routine Stage 2 action.
9. For large MTP uploads, verify the exact path and byte size. Do not require a multi-gigabyte reverse transfer solely for SHA-256.
10. Keep macOS metadata out of SD-card instructions and repository commits.
11. Preserve `LICENSE` and `NOTICE.md`. The MIT license covers only original MonkeySwitch2 material, never third-party projects or Nintendo property.
12. Do not add logos, cover art, proprietary text, firmware, or third-party code merely to make the repository look complete. “Educational purposes” is not legal immunity.
13. Preserve the distinction between `STATE IS SAFE TO RESTART`, `STATE IS UNSAFE`, and `STATE IS UNKNOWN`. Follow the official `BRICK_RISKS.md`; never replace state-specific instructions with generic “just close the game” or “always reboot” advice.
14. Recommend **microSD Express** as the verified reference medium for the Switch 2. Quality brand-name regular (`UHS-I`) microSD cards also work in kaiHEN and loaders (with HOS incompatibility popups and `UHS-I` bus speed limits), so do not attribute `fsp-srv` NAND bricks to `UHS-I` cards; warn instead against counterfeit/no-name SD cards and flashcarts (`MIG Switch`) for the Civ 7 entry point.

## Editing checklist

- Update both languages in the same change.
- Use relative Markdown links and check that every target exists.
- Preserve exact paths, button names, version numbers, hashes, and command argument order.
- Mark untested game/host combinations as unverified.
- Do not add new documentation files unless they improve navigation or cover a distinct topic.
- Before committing, search for secrets, personal paths, and local-only dependencies.

Required local checks:

```bash
python3 tools/validate_docs.py
git diff --check
git status --short
```

The validator uses only the Python standard library. It checks local links, Russian/English file parity, obvious key assignments, private paths, and required ignore rules.
