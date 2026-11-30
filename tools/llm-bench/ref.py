import re, unicodedata
from collections import OrderedDict, Counter

def parse_duration(s):
    m = re.fullmatch(r'(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?', s or '')
    if not s or not m: raise ValueError(s)
    h, mi, se = (int(x) if x else 0 for x in m.groups())
    return h * 3600 + mi * 60 + se

def merge_intervals(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out

def int_to_roman(n):
    if not 1 <= n <= 3999: raise ValueError(n)
    r = ''
    for v, s in [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
        while n >= v: r += s; n -= v
    return r

class LRUCache:
    def __init__(self, capacity): self.c = capacity; self.d = OrderedDict()
    def get(self, k):
        if k not in self.d: return -1
        self.d.move_to_end(k); return self.d[k]
    def put(self, k, v):
        self.d[k] = v; self.d.move_to_end(k)
        if len(self.d) > self.c: self.d.popitem(last=False)

def slugify(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return '-'.join(re.findall(r'[a-z0-9]+', t))

def parse_csv_line(line):
    out, f, q, i = [], '', False, 0
    while i < len(line):
        c = line[i]
        if q:
            if c == '"' and i + 1 < len(line) and line[i+1] == '"': f += '"'; i += 1
            elif c == '"': q = False
            else: f += c
        elif c == '"': q = True
        elif c == ',': out.append(f); f = ''
        else: f += c
        i += 1
    out.append(f); return out

def top_k_words(text, k):
    w = [x.strip("'") for x in re.findall(r"[a-z']+", text.lower())]
    c = Counter(x for x in w if x)
    return [x for x, _ in sorted(c.items(), key=lambda p: (-p[1], p[0]))[:k]]

def valid_ipv4(s):
    p = s.split('.')
    return len(p) == 4 and all(x.isdigit() and x.isascii() and (x == '0' or not x.startswith('0')) and int(x) <= 255 for x in p)

def flatten(items):
    out = []
    for x in items:
        if isinstance(x, (list, tuple)): out.extend(flatten(x))
        else: out.append(x)
    return out

def diff_dicts(o, n):
    return {'added': {k: n[k] for k in n if k not in o}, 'removed': {k: o[k] for k in o if k not in n},
            'changed': {k: (o[k], n[k]) for k in o if k in n and o[k] != n[k]}}

def semver_compare(a, b):
    def key(v):
        core, _, pre = v.partition('-')
        nums = tuple(int(x) for x in core.split('.'))
        if not pre: return (nums, 1, ())
        return (nums, 0, tuple((0, int(i), '') if i.isdigit() else (1, 0, i) for i in pre.split('.')))
    ka, kb = key(a), key(b)
    return (ka > kb) - (ka < kb)

def binary_search(arr, x):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] < x: lo = mid + 1
        elif arr[mid] > x: hi = mid - 1
        else: return mid
    return -1

if __name__ == '__main__':
    from tasks import TASKS
    for t in TASKS:
        exec(t[3], globals()); print('ok', t[0])
