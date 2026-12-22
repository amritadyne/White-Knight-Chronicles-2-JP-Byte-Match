"""Unmatched functions of an address range: unm.py LO HI -> address and size, in address order."""
import sys
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tools/research')
from shape_scan import fs, m
lo, hi = int(sys.argv[1], 16), int(sys.argv[2], 16)
u = [(a, s) for a, s in sorted(fs.items()) if lo <= a < hi and a not in m]
print(len(u), 'functions,', sum(s for a, s in u), 'bytes;', sum(1 for a in fs if lo <= a < hi and a in m), 'matched')
print(' '.join('%x:%d' % x for x in u))
