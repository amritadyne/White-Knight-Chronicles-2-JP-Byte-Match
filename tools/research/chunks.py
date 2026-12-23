"""Finds 12-instruction chunks (registers renamed, stack and TOC offsets ignored)
that recur between functions, and how much of the unmatched code over 512 bytes
they cover. Needs progress/report.json of the current check. From the root:

    PYTHONHASHSEED=0 python tools/research/chunks.py     # -> build/research/chunks.pkl
    python tools/research/twins.py                       # families -> docs/research/large_families.txt
"""
import sys, json, struct, time, pickle
sys.path.insert(0, 'tools')
from multiprocessing import Pool
from collections import Counter, defaultdict
import common
N = 12
def norm(w):
    """(skeleton without registers, register fields in order, touches the stack)"""
    op = w >> 26; d, a, b, c = (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31, (w >> 6) & 31
    if op == 18: return (18, w & 3), (), False
    if op == 16: return (16, d & 0x1e, a & 3, w & 3), (), False
    if op == 19: return (19, d, a, w & 0x7ff), (), False
    if op in (59, 63): return (op, w & 0x3f if w & 0x20 else w & 0x7ff), (('f', d), ('f', a), ('f', b)) + ((('f', c),) if w & 0x20 else ()), False
    if op == 31 or op == 4: return (op, w & 0x7ff), (d, a, b), a == 1
    if op in (20, 21, 23, 30): return (op, w & 0xffff), (d, a), False
    imm = w & 0xffff
    if a in (1, 2): imm = 0
    r = ('f', d) if 48 <= op <= 55 else d
    return (op, imm), (r, a), a == 1
def work(job):
    out = []
    for addr, words in job:
        ins = [norm(w) for w in words]; hs = []
        for i in range(len(ins) - N + 1):
            win = ins[i:i + N]
            if sum(x[2] for x in win) > 3: hs.append(0); continue
            names, key = {1: 'sp', 2: 'toc'}, []
            for s, regs, _ in win:
                key.append((s, tuple(names.setdefault(r, len(names)) for r in regs)))
            hs.append(hash(tuple(key)) if len({k[0] for k in key}) > 5 else 0)
        out.append((addr, hs))
    return out
if __name__ == '__main__':
    import os; os.makedirs('build/research', exist_ok=True)
    t = time.time(); F = common.load_functions(); o = common.Original()
    rep = json.load(open('progress/report.json')); done = set(); cat = {}
    for u in rep['units']:
        for f in u['functions']:
            a = int(f['metadata']['virtualAddress']); cat[a] = u['metadata']['progressCategories'][0]
            if f['fuzzyMatchPercent'] >= 100: done.add(a)
    items = [(a, struct.unpack(f'>{s//4}I', o.read(a, s // 4 * 4))) for a, s in F.items() if s >= N * 4 and a in cat]
    items.sort(key=lambda x: -len(x[1])); jobs = [items[i::96] for i in range(96)]
    with Pool(8) as p: H = dict(x for r in p.imap_unordered(work, jobs) for x in r)
    where = defaultdict(set)
    for a, hs in H.items():
        for h in set(hs): where[h].add(a)
    where.pop(0, None)
    big = [a for a in H if a not in done and F[a] > 512]
    def cover(test):
        c = Counter(); tot = Counter()
        for a in big:
            hs = H[a]; hit = bytearray(len(hs) + N)
            for i, h in enumerate(hs):
                if h and test(h, a): hit[i:i + N] = b'\1' * N
            c[cat[a]] += sum(hit) * 4; tot[cat[a]] += F[a]
        return {k: f'{100*c[k]/tot[k]:.1f}%' for k in tot} | {'all': f'{100*sum(c.values())/sum(tot.values()):.1f}%'}
    print(len(big), 'large unmatched,', sum(F[a] for a in big), 'bytes')
    D = {h: len(s & done) for h, s in where.items() if len(s) > 1}
    print('chunk also in an already matched function:', cover(lambda h, a: D.get(h, 0) > 0))
    for k in (2, 5, 20): print(f'chunk in >= {k} functions:', cover(lambda h, a: len(where[h]) >= k))
    bigs = set(big); top = sorted(((len(s & bigs), len(s), D.get(h, 0), h) for h, s in where.items() if len(s) >= 20), reverse=True)
    print('chunks in >=20 functions:', len(top)); print('most common (in big, in all, matched):', [x[:3] for x in top[:12]])
    pickle.dump({'H': H, 'done': done}, open('build/research/chunks.pkl', 'wb')); print(round(time.time() - t), 's')
