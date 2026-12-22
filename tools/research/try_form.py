"""Try a permute.py form on functions before adding it to the tool.

    python3 tools/research/try_form.py <form.py[,more.py]|-> "<expr>" ADDR...

Each form file is executed in permute.py's namespace (so it can use and
override its helpers; pass - to use permute.py as it is). <expr> is
evaluated with d (the lifted declarations), code (the lifted function)
and c (callees) and must give a list of (decls, code) pairs, e.g.
"[(d, v) for v in counted_loops(code)]" or "field_globals(d, code)".
Every variant is compiled with tools/try.py; prints the scores.
Safe alongside a pipeline (writes only build/try/tf.cpp).
"""
import subprocess
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
import permute as P  # noqa: E402
from common import Original, load_functions  # noqa: E402
from lift import lift, arity_finder, file_text  # noqa: E402

if sys.argv[1] != '-':
    for path in sys.argv[1].split(','):
        exec(Path(path).read_text(), P.__dict__)
orig = Original()
funcs = load_functions()
ar = arity_finder(orig, funcs)
out = ROOT / 'build' / 'try' / 'tf.cpp'
out.parent.mkdir(parents=True, exist_ok=True)
for a in sys.argv[3:]:
    A = int(a, 16)
    d, code, c = lift(A, struct.unpack(f'>{funcs[A] // 4}I', orig.read(A, funcs[A])), ar)
    forms = eval(sys.argv[2], P.__dict__, {'d': d, 'code': code, 'c': c})
    res = []
    for dd, v in forms:
        out.write_text(file_text([], c, [(A, dd, v)]))
        r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'try.py'), str(out)], capture_output=True, text=True, cwd=ROOT)
        first = (r.stdout + r.stderr).split('\n')[0].split()
        res.append(first[1] if len(first) > 1 else 'error')
    print(a, len(forms), res)
