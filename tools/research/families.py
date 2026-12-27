"""Families among the unmatched functions, to solve one and port the rest.
Needs a current build/check.log.
  python tools/research/families.py [MAX] [MIN]        groups with alike opcodes
      (at most MAX bytes, default 700; similarity MIN, default 0.9)
  python tools/research/families.py -c [MAX] [COUNT]   functions sharing a callee
Prints 'address:size' lists, for -c after the callee and its number of
unmatched callers."""
import struct
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher

sys.path.insert(0, 'tools')
from common import Original, load_functions

LOW, HIGH = 0x10240, 0xa1ff20
CALLS = '-c' in sys.argv
ARGS = [a for a in sys.argv[1:] if a != '-c']
MAX = int(ARGS[0]) if ARGS else 700
F = load_functions()
ORIG = Original()
MATCHED = {int(l[:8], 16) for l in open('build/check.log') if ' MATCH' in l}


def words(a, s):
    return struct.unpack('>%dI' % (s // 4), ORIG.read(a, s))


TODO = sorted((s, a) for a, s in F.items() if LOW <= a < HIGH and a not in MATCHED and 100 <= s <= MAX)


def by_callee(count):
    calls = defaultdict(list)
    for s, a in TODO:
        seen = set()
        for i, x in enumerate(words(a, s)):
            if x >> 26 == 18 and x & 1:
                t = x & 0x3fffffc
                seen.add(a + 4 * i + t - ((t & 0x2000000) << 1))
        for t in seen:
            calls[t].append((s, a))
    for t, l in sorted(calls.items(), key=lambda x: -len(x[1]))[:count]:
        print('%08x' % t, len(l), ' '.join('%08x:%d' % (a, s) for s, a in l[:14]))


def by_shape(least):
    ops = [[(x >> 26, (x >> 1) & 0x3ff if x >> 26 in (31, 63) else 0) for x in words(a, s)] for s, a in TODO]
    counts = [Counter(o) for o in ops]
    parent = list(range(len(TODO)))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i in range(len(TODO)):
        for j in range(i + 1, len(TODO)):
            if TODO[j][0] > TODO[i][0] * 1.08 + 4:
                break
            if find(i) == find(j):
                continue
            n = len(ops[i]) + len(ops[j])
            if 2 * sum((counts[i] & counts[j]).values()) / n < least:
                continue
            if SequenceMatcher(None, ops[i], ops[j], False).ratio() >= least:
                parent[find(j)] = find(i)
    groups = defaultdict(list)
    for i, f in enumerate(TODO):
        groups[find(i)].append(f)
    for g in groups.values():
        if len(g) > 1:
            print(len(g), ' '.join('%08x:%d' % (a, s) for s, a in g))


if CALLS:
    by_callee(int(ARGS[1]) if len(ARGS) > 1 else 40)
else:
    by_shape(float(ARGS[1]) if len(ARGS) > 1 else 0.9)
