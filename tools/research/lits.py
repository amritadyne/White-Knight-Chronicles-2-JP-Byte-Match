"""The float constant or pointer behind each TOC load of a function.
  python tools/research/lits.py ADDR..."""
import struct
import sys

sys.path.insert(0, 'tools')
from common import OPD, Original, load_functions

ORIG = Original()
F = load_functions()
raw = ORIG.read(*OPD)
TOC = dict(struct.unpack('>II', raw[i:i + 8]) for i in range(0, len(raw) - 7, 8))
for h in sys.argv[1:]:
    a = int(h, 16)
    toc = TOC.get(a) or TOC[min(TOC, key=lambda x: abs(x - a))]
    out = []
    for x in struct.unpack('>%dI' % (F[a] // 4), ORIG.read(a, F[a])):
        if (x >> 16) & 31 == 2 and x >> 26 in (32, 48):
            off = (x & 0xffff) - ((x & 0x8000) << 1)
            v = ORIG.read(toc + off, 4)
            out.append('%d:%s' % (off, '%.9gf' % struct.unpack('>f', v)
                                  if x >> 26 == 48 else v.hex()))
    print(h, ' '.join(out))
