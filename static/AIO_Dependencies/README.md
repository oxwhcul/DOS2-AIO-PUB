# AIO_Dependencies - pinned Script Extender v60 + LeaderLib (public, MIT)

Pinned, hash-checked copies of the shared dependencies the AIO packs need. Built by the public repo DOS2-AIO-PUB.
Script Extender and LeaderLib are MIT-licensed; the notices are in LICENSES/ and NOTICE.md. OdinCore is NOT here any more: it ships in the private repo's AIO_OdinCore pack (its icon atlas holds third-party art).

## What is pinned
| Item | Version | SHA-256 |
|---|---|---|
| Script Extender package (signed, Norbyte key verified) | v60.0.0.0, commit c9ccfae9, built 2025-04-01 | 7723bc4c1d83e4844d8463ff21e19e78a00b22dd3427790988746f7ec9c41edd |
| OsiExtenderEoCApp.dll (inside package) | v60 | 31d73b543edb155692a02707c6b597b4cb848180431bf88541e92ec8201a3151 |
| Updater dxgi.dll (updater_v5, 2022-09-19) | v5 | a7602ea8a5b3e8a0c7e1d14179b0e32fd7dfc50da440440d0b2bed8e7f1e176b |
| LeaderLib - Definitive Edition pak | 1.7.31.17, UUID 7e737d2f-31d2-4751-963f-be6ccc59cd0c | 5a33e31395c8d5c8332979d27ac1614fbef1618ebd2de36e688093eed286fdd2 |

Why v60 and not v59: the Odinblade pack mods (2143241477, 2006271689) require extender 60 and two QoL mods need 59+.
v59 (digest f92bc1e9...) was reviewed first but cannot run them. v60 is the newest the manifest serves.

## Install (Windows, game closed, Steam client may stay open)
1. Script Extender updater + pin: copy the 3 files in ScriptExtender/bin/ into the game's bin folder
   (Steam: ...\steamapps\common\Divinity Original Sin 2\DefEd\bin\, next to EoCApp.exe).
   If you already have a dxgi.dll or OsirisExtenderSettings.json there, back them up first (merge settings, keep the one from here for dxgi.dll).
2. Local update source: copy the folder C_DOS2SE to C:\DOS2SE  (so C:\DOS2SE\Channels\Release\Manifest2.json exists).
   The updater is pointed here (file:///C:/DOS2SE/Channels/) so it can never fetch a newer or older version from the internet.
3. Pre-seed the cache: copy everything in ScriptExtender/cache/ into %LOCALAPPDATA%\DOS2ScriptExtender\
   (result: ...\DOS2ScriptExtender\Manifest-Release.json and ...\DOS2ScriptExtender\ScriptExtender\60.0.0.0_7723bc4c...\OsiExtenderEoCApp.dll). Overwrite the old Manifest-Release.json.
4. Mods: copy the .pak file from Mods/ into
   %USERPROFILE%\Documents\Larian Studios\Divinity Original Sin 2 Definitive Edition\Mods\
5. Do NOT subscribe to Workshop LeaderLib (1499447796) (nor OdinCore 1512583281, which the private AIO_OdinCore pins). If already subscribed, unsubscribe in Steam first.
   Same UUIDs: a Workshop copy would sit beside/override these files and auto-update, defeating the pin. (Which copy wins was not tested on the box.)
6. Enable mods in the in-game Mod Manager in the combined order (LOAD_ORDER.md), or merge modsettings_snippet.xml into the profile's modsettings.lsx.
7. Check in game: title screen shows the Script Extender version (60); Mod Manager shows LeaderLib 1.7.31.17.
   Expected: no updater error dialog. If one appears, the game still loads the cached DLL.

## Verify any time
- Windows PowerShell: Get-FileHash <file> -Algorithm SHA256, compare with SHA256SUMS.txt.
- Re-check the package signature: python tools/verify_package_signature.py C_DOS2SE/Channels/Release/Packages/*.package
- Rollback risk: the updater verifies the package signature, but NOT that the manifest digest equals the package bytes, and a signed older package could be served by a rewritten manifest. Pointing ManifestURL at the local manifest removes that.
- The pin config uses TargetResourceDigest + TargetVersion + local ManifestURL. DisableUpdates is NOT used: it does not exist in the shipped updater (added later in source).

## Fallbacks
- Dead-URL variant: set ManifestURL to "http://127.0.0.1:9/" - fetch fails, an error dialog appears, cached v60 still loads. Then C:\DOS2SE is unnecessary.
- Direct load without the updater (untested, unsupported): rename OsiExtenderEoCApp.dll to dxgi.dll, put it with libprotobuf-lite.dll in the bin folder.
- Remove the pin: delete ScriptExtenderUpdaterConfig.json.

## Limits and risks
- Pinned = no automatic compatibility with future game patches or newer mods that need extender 61+. Update by hand after review.
- The file:// manifest and cache seeding follow the updater source but were not run on Windows (box is Linux).
- The binaries are signed by Norbyte's updater key only (no Authenticode); the source-to-binary match was not rebuilt.
- v60 includes ~30 commits from community contributor (Kamil/PinewoodPip fork) merged into Norbyte's repo; reviewed the IO/updater/sandbox deltas: no network, process or sandbox changes.
- Ext.Utils.GetCommandLineParams() in v60 exposes the game command line to mods (minor).
- Licences: Script Extender (Copyright (c) 2018 Norbyte) and LeaderLib (Copyright (c) 2018 LaughingLeader) are MIT; the extender binaries embed third-party libraries (LICENSES/third_party/). Keep LICENSES/ and NOTICE.md with any copy.
