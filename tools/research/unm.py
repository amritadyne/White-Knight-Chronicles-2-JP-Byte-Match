"""Unmatched functions of an address range, by the last check (build/check.log):
unm.py LO HI -> address:size, smallest first."""
import re, sys
sys.path.insert(0, 'tools')
from common import load_functions
lo, hi = int(sys.argv[1], 16), int(sys.argv[2], 16)
m = {int(l.split()[0], 16) for l in open('build/check.log') if re.match(r'^[0-9a-f]{8} .* MATCH ', l)}
u = sorted((s, a) for a, s in load_functions().items() if lo <= a < hi and a not in m)
print(len(u), 'functions,', sum(s for s, a in u), 'bytes')
print(' '.join('%x:%d' % (a, s) for s, a in u))
