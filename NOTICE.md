# NOTICE / credits

This public repo and its release packs contain only content whose licence allows redistribution (MIT), each shipped with its
licence and copyright notice (LICENSES/, copied into every pack). All credit goes to the original authors; please rate and
support the originals on the Steam Workshop / GitHub. Not affiliated with Larian Studios, Norbyte or the mod authors.
Divinity: Original Sin 2 is a trademark of Larian Studios; the mods need a legal copy of the game.

## Bundled components
| Component | Author | Workshop ID | Version | Licence | Copyright | Source | Licence file |
|---|---|---|---|---|---|---|---|
| Norbyte's Script Extender (ositools) package + updater | Norbyte | - (GitHub) | v60.0.0.0 / updater_v5 | MIT | Copyright (c) 2018 Norbyte | https://github.com/Norbyte/ositools | LICENSES/ositools_MIT_Norbyte.txt |
| LeaderLib - Definitive Edition | LaughingLeader | 1499447796 | 1.7.31.17 | MIT | Copyright (c) 2018 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/LeaderLib | LICENSES/LeaderLib_MIT_LaughingLeader.txt |
| Bartering Tweaks | LaughingLeader | 1499450313 | 1.3.5.0 | MIT | Copyright (c) 2018 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/BarteringTweaks | LICENSES/BarteringTweaks_MIT_LaughingLeader.txt |
| Summoning Tweaks | LaughingLeader | 1502424642 | 1.3.4.4 | MIT | Copyright (c) 2018 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/SummoningTweaks | LICENSES/SummoningTweaks_MIT_LaughingLeader.txt |
| Party Size Evolved | LaughingLeader | 1503849808 | 1.3.2.0 | MIT | Copyright (c) 2018 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/PartySizeEvolved | LICENSES/PartySizeEvolved_MIT_LaughingLeader.txt |
| Full Loot | LaughingLeader | 1542296201 | 1.1.1.0 | MIT | Copyright (c) 2018 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/FullLoot | LICENSES/FullLoot_MIT_LaughingLeader.txt |
| Party AI Control | LaughingLeader | 2972918315 | 1.0.1.0 | MIT | Copyright (c) 2022 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/PartyAIControl | LICENSES/PartyAIControl_MIT_LaughingLeader.txt |
| Lady Vengeance Storage Chest Fixer | LaughingLeader | 1966757974 | 1.0.5.1 | MIT | Copyright (c) 2020 LaughingLeader | https://github.com/LaughingLeader-DOS2-Mods/LadyVengeanceStorageChestFixer | LICENSES/LadyVengeanceStorageChestFixer_MIT_LaughingLeader.txt |

The paks are the unmodified Steam Workshop files (byte-identical, SHA-256 pinned in manifest/workshop.json); the authors publish
the same mods' source under MIT in the GitHub repos listed. Version = the module version in meta.lsx.

## Third-party material inside those components
- Script Extender binaries embed: libprotobuf-lite (BSD-3-Clause, Google), jsoncpp (MIT/public domain), libcurl (curl licence),
  TinyCrypt (BSD-3-Clause, Intel), tinyxml2 (zlib), Lua (MIT, Lua.org PUC-Rio). Notices: LICENSES/third_party/.
- LeaderLib bundles the Lua libraries serpent, inspect.lua, maf and smallfolk (all MIT; notices kept in their source files inside the pak).
- Icons from game-icons.net (CC BY 3.0) in LeaderLib, Bartering Tweaks (Coins by Delapouite), Party Size Evolved (Circle claws by Lorc)
  and Party AI Control, as credited by the author. See LICENSES/third_party/game-icons_CC-BY-3.0.txt.

## Deliberately NOT in this repo
- All Odinblade mods, including OdinCore and the 8 class mods + Spectre: the code is MIT, but the skill icons are credited to third parties
  (Larian, Riot Games, Blizzard, Wizards of the Coast, Valve, Hi-Rez, The Pokemon Company and individual artists) and they all sit in
  OdinCore's shared icon atlas. Redistribution of that art could not be confirmed, so they stay in the private repo.
- Every other mod of the AIO pack (Helaene, Heaphaistos, Cleric, the other QoL mods, Reroll Vendor's Items): no licence that allows redistribution.
