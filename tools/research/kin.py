"""Families of unmatched functions, each with its nearest matched function.
  python3 tools/research/kin.py [-p] [-n MAXBYTES] [LO HI]
Groups the unmatched functions of a range that have the same code (registers,
call targets, TOC offsets and immediates masked), and names the matched
function sharing most of their 5-instruction chunks: the source to start from.
-p: only functions with landing pads (they call _Unwind_Resume). Reads
progress/report.json. Prints: bytes saved, members, size, likeness, matched
function and its source file, members."""
import json, struct, sys, re
from collections import defaultdict
sys.path.insert(0, 'tools')
from common import Original, load_functions, UNWIND_RESUME

args = sys.argv[1:]
pads = '-p' in args and not args.remove('-p')
cap = 1024
if '-n' in args:
    i = args.index('-n'); cap = int(args[i + 1]); del args[i:i + 2]
LO, HI = [int(x, 16) for x in args[:2]] if len(args) > 1 else (0x10240, 0xa1ff20)
F, O = load_functions(), Original()
REP = json.load(open('progress/report.json'))
DONE, SRC = set(), {}
for u in REP['units']:
    for f in u.get('functions', []):
        if f.get('fuzzyMatchPercent', 0) >= 100:
            DONE.add(int(f['metadata']['virtualAddress']))


def words(a):
    return struct.unpack('>%dI' % (F[a] // 4), O.read(a, F[a] & ~3))


def strict(x):
    op = x >> 26
    if op == 18: return op << 26 | x & 1
    if op == 16: return x & 0xffff0000
    if (x >> 16) & 31 == 2 or op in (14, 15, 10, 11, 7): return x & 0xffff0000
    if 32 <= op <= 58: return x & 0xffff0003
    return x


def loose(x):
    op = x >> 26
    if op in (4, 31, 59, 63, 19): return x & 0xfc0007ff
    if op in (16, 18): return op << 26
    return x & (0xfc000000 if (x >> 16) & 31 != 1 else 0xfc1f0000)


def has_pad(a, w):
    for i, x in enumerate(w):
        if x >> 26 == 18:
            d = ((x & 0x3fffffc) ^ 0x2000000) - 0x2000000
            if a + 4 * i + d in UNWIND_RESUME: return True
    return False


def chunks(w):
    l = [loose(x) for x in w]
    return {hash(tuple(l[i:i + 5])) for i in range(len(l) - 4)}


index, size = defaultdict(list), {}
for a in F:
    if a in DONE and 40 <= F[a] <= 4 * cap:
        c = chunks(words(a)); size[a] = len(c)
        for h in c: index[h].append(a)
groups = defaultdict(list)
for a in sorted(F):
    if a in DONE or not LO <= a < HI or not 32 <= F[a] <= cap: continue
    w = words(a)
    if pads and not has_pad(a, w): continue
    groups[tuple(strict(x) for x in w)].append(a)
out = []
for g, m in groups.items():
    c = chunks(words(m[0])); votes = defaultdict(int)
    for h in c:
        if len(index.get(h, ())) < 400:
            for b in index.get(h, ()): votes[b] += 1
    best = max(votes, key=lambda b: votes[b] / (len(c) + size[b] - votes[b]), default=0)
    like = votes[best] / (len(c) + size[best] - votes[best]) if best else 0
    out.append((len(m) * F[m[0]], len(m), F[m[0]], like, best, m))
for t, n, s, like, best, m in sorted(out, key=lambda r: (-r[1], r[2])):
    print('%6d x%-3d %4d %.2f %08x  %s' % (t, n, s, like, best, ' '.join('%08x' % a for a in m[:40])))
