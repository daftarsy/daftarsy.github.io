"""يرفع الملفات الناقصة على إصدار grade9: python upload.py"""
import hashlib, json, subprocess, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from build import FILES

REPO, TAG = 'daftarsy/daftarsy.github.io', 'grade9'
cred = subprocess.run(['git', 'credential', 'fill'], input='protocol=https\nhost=github.com\nusername=daftarsy\n\n', capture_output=True, text=True, check=True).stdout
TOKEN = dict(l.split('=', 1) for l in cred.splitlines() if '=' in l)['password']

def api(method, url, data=None, kind='application/json'):
    req = urllib.request.Request(url, data, {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': kind, 'Accept': 'application/vnd.github+json'}, method=method)
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read() or 'null')

base = f'https://api.github.com/repos/{REPO}/releases'
assert api('GET', 'https://api.github.com/user')['login'] == 'daftarsy'
try:
    rel = api('GET', f'{base}/tags/{TAG}')
except urllib.error.HTTPError as e:
    if e.code != 404: raise
    rel = api('POST', base, json.dumps({'tag_name': TAG, 'name': 'ملفات الصف التاسع', 'body': 'كتب التاسع وأسئلة الدورات والسلالم والحلول. الموقع: https://daftarsy.github.io'}).encode())

def assets():
    out, page = {}, 1
    while part := api('GET', f'{base}/{rel["id"]}/assets?per_page=100&page={page}'):
        out |= {x['name']: x for x in part}
        page += 1
    return out

ok = lambda x, path: x['state'] == 'uploaded' and x['digest'] == 'sha256:' + hashlib.sha256(path.read_bytes()).hexdigest()

def put(item):
    name, path = item
    for left in (2, 1, 0):
        try:
            if name in have: api('DELETE', have.pop(name)['url'])  # نسخة ناقصة أو قديمة
            api('POST', f'https://uploads.github.com/repos/{REPO}/releases/{rel["id"]}/assets?name={name}', path.read_bytes(), 'application/pdf')
            return print('ok', name, flush=True)
        except Exception as e:
            print('retry' if left else 'FAILED', name, repr(e)[:120], flush=True)
            have.update({k: v for k, v in assets().items() if k == name})

have = assets()
todo = [(n, p) for n, p in FILES.items() if not (n in have and ok(have[n], p))]
print('to upload', len(todo), flush=True)
with ThreadPoolExecutor(4) as pool: list(pool.map(put, sorted(todo, key=lambda x: x[1].stat().st_size)))
now = assets()
missing = [n for n, p in FILES.items() if not (n in now and ok(now[n], p))]
print('on GitHub', len(now), 'missing', missing)
assert not missing
