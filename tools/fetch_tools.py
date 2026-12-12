#!/usr/bin/env python3
"""Download + verify the pinned third-party build inputs listed in manifest/tools.json
(steamcmd, LSLib and, where pinned, the Script Extender package + updater).
usage: fetch_tools.py <cache_dir>   (extracts steamcmd to <cache_dir>/steamcmd and LSLib to <cache_dir>/lslib)"""
import os, sys, tarfile, zipfile, hashlib
from common import load, download, die
cache = os.path.abspath(sys.argv[1]); T = load('tools.json'); dl = cache + '/dl'
FILES = {'steamcmd': 'steamcmd_linux.tar.gz', 'lslib': 'lslib.zip', 'script_extender_package': 'se.package', 'script_extender_updater': 'updater.zip'}
for key, fn in FILES.items():
    if key in T: download(T[key]['url'], dl + '/' + fn, T[key]['sha256'])
os.makedirs(cache + '/steamcmd', exist_ok=True); tarfile.open(dl + '/steamcmd_linux.tar.gz').extractall(cache + '/steamcmd', filter='data')
os.makedirs(cache + '/lslib', exist_ok=True); zipfile.ZipFile(dl + '/lslib.zip').extractall(cache + '/lslib')
# inner-file pins (defence in depth: the zip hash already covers them)
for key in ('script_extender_package', 'script_extender_updater'):
    if key not in T: continue
    z = zipfile.ZipFile(dl + '/' + FILES[key])
    for name, want in T[key]['members'].items():
        got = hashlib.sha256(z.read(name)).hexdigest()
        if got != want: die('inner file %s of %s differs: %s != %s' % (name, key, got, want))
print('tools verified:', ', '.join(k for k in FILES if k in T))
