"""Aligned diff of one compiled file against the original: rd.py FILE... (reads its `// as` and `// flags:` lines)"""
import sys, re; sys.path[:0] = ['tools', 'tools/research']
from pathlib import Path
import tpl as t
from check import compile_texts
from common import Object
for p in sys.argv[1:]:
    s = Path(p).read_text(); m = re.search(r'^// flags: (.*)$', s, re.M)
    r = compile_texts({0: s}, (m.group(1) if m else t.HK).split())[0]
    if isinstance(r, str): print(r[:1500]); continue
    Path('build/try/rd.o').write_bytes(r)
    al = t.aliases(s) or {'.fn_' + x: int(x, 16) for x in re.findall(r'\bfn_([0-9a-f]{8})\([^;]*$', s, re.M)}
    for sym, a in al.items():
        z = t.score(Object(r), a, al); print('%08x %.1f%% %.3f' % (a, z[0], z[2]))
        if not z[1] and z[6]: t.show('build/try/rd.o', z[6], a)
