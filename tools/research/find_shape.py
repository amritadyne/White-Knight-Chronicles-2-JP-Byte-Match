"""List near-misses whose lifted code matches a regular expression,
closest first:

    python3 tools/research/find_shape.py ADDRS_FILE REGEX [MAX_BYTES]

ADDRS_FILE: hex addresses, one per line (e.g. the unmatched functions of
build/check_unpruned.log). Lifts each one in memory (nothing written).
Example, counted loops over records:
    ... '(v\\d+) = \\(u32\\)\\(\\(char\\*\\)\\1 \\+ \\d+\\);'
"""
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from common import Original, load_functions  # noqa: E402
from lift import lift, arity_finder  # noqa: E402

orig = Original()
f = load_functions()
ar = arity_finder(orig, f)
log = (ROOT / 'build' / 'check_unpruned.log').read_text()
pc = {a: float(p) for a, p in re.findall(r'^([0-9a-f]{8}) +([\d.]+)%', log, re.M)}
pat = re.compile(sys.argv[2], re.M)
cap = int(sys.argv[3]) if len(sys.argv) > 3 else 1 << 30
out = []
for a in Path(sys.argv[1]).read_text().split():
    A = int(a, 16)
    if f.get(A, 0) > cap:
        continue
    try:
        d, code, c = lift(A, struct.unpack(f'>{f[A] // 4}I', orig.read(A, f[A])), ar)
    except Exception:
        continue
    if pat.search(code):
        out.append((pc.get(a, 0), a, f[A]))
out.sort(reverse=True)
print(len(out))
for p, a, n in out:
    print(a, p, n)
