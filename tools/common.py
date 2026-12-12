# shared helpers: pinned-download verification
import hashlib, json, os, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''): h.update(c)
    return h.hexdigest()
def load(name):
    return json.load(open(os.path.join(REPO, 'manifest', name)))
def die(msg):
    print('::error::' + msg); sys.exit(1)
def download(url, dest, expect, tries=4):
    """download url -> dest and verify sha256 == expect (anti-tampering pin). Retries only on network errors, never on a hash mismatch."""
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'dos2-aio-build'})
            with urllib.request.urlopen(req, timeout=120) as r, open(dest, 'wb') as o:
                while True:
                    c = r.read(1 << 20)
                    if not c: break
                    o.write(c)
            break
        except Exception as e:
            print('download failed (%s), try %d/%d' % (e, i + 1, tries))
            if i == tries - 1: die('could not download ' + url)
            time.sleep(5 * (i + 1))
    got = sha256_file(dest)
    if got != expect:
        os.remove(dest)
        die('HASH MISMATCH for %s\n  expected %s\n  got      %s\n  Refusing to continue (anti-tampering lock).' % (url, expect, got))
    print('ok  %s  %s' % (expect[:12], url))
