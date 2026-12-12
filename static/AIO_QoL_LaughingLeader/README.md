# AIO_QoL_LaughingLeader - LaughingLeader's QoL mods (public, MIT)

Six quality-of-life mods by LaughingLeader, unmodified (byte-identical to the Steam Workshop files, SHA-256 in SHA256SUMS.txt).
All MIT-licensed: licence + copyright notice for each mod in LICENSES/, credits in NOTICE.md. Built by the public repo DOS2-AIO-PUB.

| Mod | Workshop ID | Author | Needs (SE = Script Extender) | Source |
|---|---|---|---|---|
| Bartering Tweaks | 1499450313 | LaughingLeader | SE 51+ (1 LeaderLib call, LeaderLib optional) | https://github.com/LaughingLeader-DOS2-Mods/BarteringTweaks |
| Summoning Tweaks | 1502424642 | LaughingLeader | SE 58+, LeaderLib | https://github.com/LaughingLeader-DOS2-Mods/SummoningTweaks |
| Party Size Evolved | 1503849808 | LaughingLeader | SE 56+, LeaderLib | https://github.com/LaughingLeader-DOS2-Mods/PartySizeEvolved |
| Full Loot | 1542296201 | LaughingLeader | none | https://github.com/LaughingLeader-DOS2-Mods/FullLoot |
| Party AI Control | 2972918315 | LaughingLeader | SE 59+, LeaderLib >= 1.7.31.10 | https://github.com/LaughingLeader-DOS2-Mods/PartyAIControl |
| Lady Vengeance Storage Chest Fixer | 1966757974 | LaughingLeader | SE 43+ | https://github.com/LaughingLeader-DOS2-Mods/LadyVengeanceStorageChestFixer |

## Install (Windows, game closed)
1. Install AIO_Dependencies first (Script Extender v60 + LeaderLib).
2. Copy the .pak files from Mods/ to %USERPROFILE%\Documents\Larian Studios\Divinity Original Sin 2 Definitive Edition\Mods\
3. Unsubscribe from the Workshop copies of these six mods (same UUIDs; a Workshop copy would sit beside these files and auto-update).
4. Enable them in the combined load order (LOAD_ORDER.md, or merge modsettings_snippet.xml). They sit between the private AIO_QoL mods; if you only use this pack, keep their relative order.
5. Verify files: Get-FileHash <file> -Algorithm SHA256 against SHA256SUMS.txt.

## Notes
- Summoning Tweaks raises the max summon cap to 3 by default (configurable in its settings / LeaderLib Mod Settings); it stacks with class mods that add summon slots.
- Party Size Evolved changes character-creation content: best enabled before starting a NEW game.
- Bartering Tweaks and Summoning Tweaks both add books to some trader treasure tables; those tables are CanMerge, so the additions add up (no conflict).
