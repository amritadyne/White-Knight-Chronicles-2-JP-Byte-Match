"""Unmatched functions that call one vtable slot: the users of a class, which
share its layout. Needs a current build/check.log.
  python tools/research/vslot.py SLOT_OFFSET [MAX_SIZE]
      functions with `lwz r,SLOT_OFFSET(r)` and a bctrl (size at most MAX, 1000)
  python tools/research/vslot.py -t [MAX_SIZE]
      the slots with the most unmatched users (offsets from 256 up)"""
import struct
import sys
from collections import Counter

sys.path.insert(0, 'tools')
from common import Original, load_functions

LOW, HIGH = 0x10240, 0xa1ff20
TABLE = '-t' in sys.argv
ARGS = [int(a) for a in sys.argv[1:] if a != '-t']
ORIG = Original()
MATCHED = {int(l[:8], 16) for l in open('build/check.log') if ' MATCH' in l}


def slots(limit):
    """(size, address, vtable offsets called) of each unmatched function."""
    for a, s in sorted(load_functions().items()):
        if not LOW <= a < HIGH or a in MATCHED or s > limit:
            continue
        w = struct.unpack('>%dI' % (s // 4), ORIG.read(a, s))
        out = set()
        for i, x in enumerate(w):
            if x != 0x4e800421:           # bctrl
                continue
            for y in w[max(0, i - 14):i]:
                if y >> 26 == 32 and not y & 0x8000 and y >> 16 & 31 != 1:
                    out.add(y & 0xffff)
        yield s, a, out


if TABLE:
    limit = ARGS[0] if ARGS else 1000
    count = Counter(o for _, _, out in slots(limit) for o in out if o >= 256)
    for o, n in count.most_common(30):
        print(o, n)
else:
    limit = ARGS[1] if len(ARGS) > 1 else 1000
    users = sorted((s, a) for s, a, out in slots(limit) if ARGS[0] in out)
    print(len(users), ' '.join('%08x:%d' % (a, s) for s, a in users))
