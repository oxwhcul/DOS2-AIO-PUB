#!/usr/bin/env python3
"""Final checks on the public packs:
- only the expected packs exist; each has README, NOTICE.md, LICENSES/, LOAD_ORDER.md, modsettings_snippet.xml, valid SHA256SUMS.txt
- every pak is byte-identical to a pinned Workshop original, whose manifest entry is MIT with its licence file in the repo AND in the pack
- every pak lists with LSLib and has a meta.lsx"""
import os, sys, glob, subprocess
from common import load, sha256_file, REPO
BASE = os.environ['DOS2_BASE']; PAK = os.environ['DOS2_PAK']; P = BASE + '/packs'
PACKS = ['AIO_Dependencies', 'AIO_QoL_LaughingLeader']
M = load('workshop.json'); byfile = {f: (h, it) for it in M['items'] for f, h in it['files'].items()}
bad = 0
def fail(m):
    global bad; bad += 1; print('::error::' + m)
extra = sorted(set(os.listdir(P)) - set(PACKS))
if extra: fail('unexpected packs: %s' % extra)
for it in M['items']:
    L = it.get('license') or {}
    if L.get('spdx') != 'MIT': fail('%s %s is not marked MIT' % (it['id'], it['title']))
    if not os.path.isfile(os.path.join(REPO, L.get('file', '-'))): fail('licence file missing in repo: %s' % L.get('file'))
for d in PACKS:
    for f in ('README.md', 'NOTICE.md', 'LOAD_ORDER.md', 'modsettings_snippet.xml', 'LICENSES/ositools_MIT_Norbyte.txt', 'LICENSES/third_party/game-icons_CC-BY-3.0.txt'):
        if not os.path.isfile('%s/%s/%s' % (P, d, f)): fail('%s lacks %s' % (d, f))
    for p in sorted(glob.glob('%s/%s/**/*.pak' % (P, d), recursive=True)):
        f = os.path.basename(p)
        if f not in byfile: fail('unpinned pak in output: ' + p); continue
        h, it = byfile[f]
        if sha256_file(p) != h: fail('pak differs from pinned original: ' + p)
        if not os.path.isfile('%s/%s/%s' % (P, d, it['license']['file'])): fail('%s: licence %s not in pack %s' % (it['title'], it['license']['file'], d))
        print('ok  %-36s %s  MIT  %s' % (it['title'][:36], it['id'], d))
    for line in open('%s/%s/SHA256SUMS.txt' % (P, d)):
        h, rel = line.rstrip('\n').split('  ', 1)
        if sha256_file(os.path.join(P, d, rel)) != h: fail('SHA256SUMS mismatch: %s/%s' % (d, rel))
    print('SHA256SUMS ok:', d)
npk = 0
for p in sorted(glob.glob(P + '/**/*.pak', recursive=True)):
    out = subprocess.run([PAK, 'list', p], capture_output=True, text=True)
    if out.returncode or 'meta.lsx' not in out.stdout: fail('pak does not list / has no meta.lsx: ' + p); continue
    npk += 1
print('paks listed ok:', npk)
sys.exit(1 if bad else 0)
