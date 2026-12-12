#!/usr/bin/env python3
"""Anonymous Workshop download via SteamCMD (app 435150) + verify every file against manifest/workshop.json.
usage: fetch_workshop.py <steamcmd_dir> <dl_dir> <raw_dir>
Fails (exit 1) if any file's SHA-256 differs from the reviewed one, or is missing/extra."""
import os, sys, shutil, subprocess, time
from common import load, sha256_file, die
scmd, dl, raw = [os.path.abspath(a) for a in sys.argv[1:4]]
M = load('workshop.json'); APP = str(M['app_id']); items = M['items']
content = os.path.join(dl, 'steamapps/workshop/content', APP)
def have(i):
    d = os.path.join(content, i['id'])
    return os.path.isdir(d) and set(os.listdir(d)) == set(i['files'])
os.makedirs(dl, exist_ok=True)
for rnd in range(1, 5):
    todo = [i for i in items if not have(i)]
    if not todo: break
    print('round %d: %d items to download' % (rnd, len(todo)), flush=True)
    for k in range(0, len(todo), 12):
        batch = todo[k:k + 12]
        cmd = [scmd + '/steamcmd.sh', '+@ShutdownOnFailedCommand', '0', '+@NoPromptForPassword', '1', '+force_install_dir', dl, '+login', 'anonymous']
        for i in batch: cmd += ['+workshop_download_item', APP, i['id']]
        cmd += ['+quit']
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in p.stdout.splitlines():
            if 'Success' in line or 'ERROR' in line or 'rror' in line or 'imeout' in line: print('  steamcmd:', line[:200], flush=True)
    time.sleep(3)
missing = [i['id'] for i in items if not have(i)]
bad = []
for i in items:
    d = os.path.join(content, i['id'])
    if not os.path.isdir(d): continue
    for f in os.listdir(d):
        want = i['files'].get(f)
        got = sha256_file(os.path.join(d, f))
        if want != got: bad.append((i['id'], i['title'], f, want, got))
if bad:
    for b in bad: print('::error::HASH MISMATCH workshop %s (%s) file %s\n  reviewed %s\n  downloaded %s' % b)
    die('%d Workshop file(s) differ from the reviewed version. The mod was updated (or tampered with). Review it, then update manifest/workshop.json.' % len(bad))
if missing: die('could not download: ' + ', '.join(missing))
for i in items:
    for g in i['groups']:
        out = os.path.join(raw, g, i['id']); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
        for f in i['files']: shutil.copy(os.path.join(content, i['id'], f), out)
print('all %d workshop items match the pinned hashes' % len(items))
