#!/usr/bin/env python3
"""Assemble the public packs from the verified downloads:
  packs/AIO_Dependencies        Script Extender v60 package + updater + pinned updater config, LeaderLib pak
  packs/AIO_QoL_LaughingLeader  LaughingLeader's 6 QoL paks (unmodified)
Every pack gets LICENSES/, NOTICE.md, the combined load order (LOAD_ORDER.md + modsettings_snippet.xml) and SHA256SUMS.txt.
env: DOS2_BASE, DOS2_CACHE, DOS2_PAK"""
import os, sys, glob, shutil, zipfile, subprocess, tempfile, re
from common import load, REPO, sha256_file, die
import load_order as LO
BASE = os.environ['DOS2_BASE']; CACHE = os.environ['DOS2_CACHE']; PAK = os.environ['DOS2_PAK']
T = load('tools.json'); M = load('workshop.json'); P = BASE + '/packs'
os.makedirs(BASE + '/tmp', exist_ok=True)

def meta_of_pak(p):
    d = tempfile.mkdtemp(dir=BASE + '/tmp')
    r = subprocess.run([PAK, 'extract', p, d], capture_output=True, text=True)
    if r.returncode: die('cannot extract %s: %s' % (p, r.stdout + r.stderr))
    ms = glob.glob(d + '/Mods/*/meta.lsx')
    if len(ms) != 1: die('%s: expected one Mods/*/meta.lsx, found %d' % (p, len(ms)))
    mi = open(ms[0], errors='replace').read().split('id="ModuleInfo"')[1]
    a = {}
    for k, v in re.findall(r'<attribute id="(\w+)"[^>]*?value="([^"]*)"', mi): a.setdefault(k, v)   # first = ModuleInfo's own
    shutil.rmtree(d)
    return (a['Folder'], a['Name'], a['UUID'], a.get('Version') or a.get('Version64'))

def finish(out, pack, paks):
    shutil.copytree(REPO + '/LICENSES', out + '/LICENSES')
    shutil.copy(REPO + '/NOTICE.md', out + '/NOTICE.md')
    open(out + '/modsettings_snippet.xml', 'w').write(LO.snippet())
    open(out + '/LOAD_ORDER.md', 'w').write(LO.markdown_doc())
    probs = LO.check_pack(pack, [meta_of_pak(p) for p in paks])
    for x in probs: print('::error::' + x)
    if probs: sys.exit(1)
    lines = []
    for p in sorted(glob.glob(out + '/**/*', recursive=True)):
        if os.path.isfile(p) and not p.endswith('/SHA256SUMS.txt'):
            lines.append('%s  %s' % (sha256_file(p), os.path.relpath(p, out)))
    open(out + '/SHA256SUMS.txt', 'w').write('\n'.join(lines) + '\n')
    print('%s: %d files, %d paks, load order ok' % (pack, len(lines), len(paks)))

def raw_paks(group):
    out = []
    for i in [i['id'] for i in M['items'] if group in i['groups']]:
        ps = glob.glob('%s/raw/%s/%s/*.pak' % (BASE, group, i))
        if len(ps) != 1: die('expected one pak for %s/%s' % (group, i))
        out.append(ps[0])
    return out

# AIO_Dependencies
OUT = P + '/AIO_Dependencies'; shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(REPO + '/static/AIO_Dependencies', OUT); os.makedirs(OUT + '/Mods')
for p in raw_paks('_dependencies'): shutil.copy(p, OUT + '/Mods/')
digest = T['script_extender_package']['sha256']; ver = T['script_extender_package']['version']; pk = CACHE + '/dl/se.package'
os.makedirs(OUT + '/C_DOS2SE/Channels/Release/Packages', exist_ok=True)
shutil.copy(pk, OUT + '/C_DOS2SE/Channels/Release/Packages/v%s-%s.package' % (ver, digest))
cd = OUT + '/ScriptExtender/cache/ScriptExtender/%s_%s' % (ver, digest); os.makedirs(cd)
zipfile.ZipFile(pk).extractall(cd)
with zipfile.ZipFile(CACHE + '/dl/updater.zip') as z: open(OUT + '/ScriptExtender/bin/dxgi.dll', 'wb').write(z.read('dxgi.dll'))
finish(OUT, 'AIO_Dependencies', sorted(glob.glob(OUT + '/Mods/*.pak')))

# AIO_QoL_LaughingLeader
OUT = P + '/AIO_QoL_LaughingLeader'; shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(REPO + '/static/AIO_QoL_LaughingLeader', OUT); os.makedirs(OUT + '/Mods')
for p in raw_paks('QoL'): shutil.copy(p, OUT + '/Mods/')
finish(OUT, 'AIO_QoL_LaughingLeader', sorted(glob.glob(OUT + '/Mods/*.pak')))
