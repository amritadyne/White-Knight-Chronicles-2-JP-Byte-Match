"""Neighbouring unmatched functions that are copies of each other (C1/C2, D1/D2
or one template): solve one, map both. Needs a current build/check.log.
  python tools/research/copies.py [LOW HIGH]      hex range, default Havok's
Prints: size, the two addresses, share of equal instructions."""
import struct
import sys

sys.path.insert(0, 'tools')
from common import Original, load_functions

LOW, HIGH = ([int(x, 16) for x in sys.argv[1:3]] if len(sys.argv) > 2
             else (0xc80000, 0x1000000))
F = load_functions()
ORIG = Original()
MATCHED = {l[:8] for l in open('/tmp/claude-0/s/551377546439/scratchpad/newm.log') if ' MATCH' in l}


def words(a):
    b = ORIG.read(a, F[a])
    return struct.unpack('>%dI' % (len(b) // 4), b)


def mask(x):
    """An instruction without registers, branch targets and TOC offsets."""
    op = x >> 26
    if op in (16, 18):
        return op << 26
    if op in (4, 31, 59, 63):
        return x & 0xfc0007ff
    return x & (0xfc000000 if (x >> 16) & 31 == 2 else 0xfc00ffff)


addrs = [a for a in sorted(F) if LOW <= a < HIGH]
for i, a in enumerate(addrs):
    if '%08x' % a in MATCHED or F[a] < 60:
        continue
    for b in addrs[i + 1:i + 4]:
        if '%08x' % b in MATCHED or F[b] != F[a]:
            continue
        x, y = words(a), words(b)
        same = sum(mask(p) == mask(q) for p, q in zip(x, y)) / len(x)
        if same > .95:
            print('%5d %08x %08x %.2f' % (F[a], a, b, same))
        break
