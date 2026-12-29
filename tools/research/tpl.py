"""Hand-written templates for groups of identical functions (see hkgroups.py).

  python3 tools/research/tpl.py build/try/hk/NAME.cpp [-d] [-i] [-1] [flags]

One source file holds shared declarations, then `//BODY`, then the function,
written once and compiled for every address listed in `// for: addr addr ...`.
In the body: @A the address (8 hex digits), @iN the signed immediate of
instruction N of that original function, @uN unsigned, @sN its shift, @vN declarations of the
virtual functions before the one that instruction loads from the vtable, @bN the branch target
(8 hex digits). @SN the string that the Nth load from the TOC gives (from 0). `// as SYMBOL @A` names a C++ symbol. `// flags: ...` sets the
flags (default: Havok's, or -O2 with a line `// game`, which also installs
as src/game/NAME.cpp). @{a@|b@|c@} anywhere tries every alternative (on the
first address only) and reports the best; `//PERM{` ... `//}` tries the
orders of the lines between. -d diffs the best against the original, -1 uses
the first address only (a matching alternative is written back to the file),
-i installs into src/game/hkt_NAME.cpp (one file when that
matches, else one per function), with its flags and symbols."""
import bisect, itertools, re, struct, subprocess, sys
from difflib import SequenceMatcher
from pathlib import Path
sys.path.insert(0, 'tools')
import check
from check import compare, compile_texts, reloc_masks
from common import OPD, ROOT, Object, Original, load_functions
from diff import instructions, objdump
HK = '-O2 -fno-strict-aliasing -fno-exceptions'
o, fs = Original(), load_functions()
_b = o.read(*OPD)
TOCS = dict(struct.unpack_from('>II', _b, i) for i in range(0, len(_b) - 7, 8))
TS = sorted(TOCS)


def words(a):
    return struct.unpack('>%dI' % (fs[a] // 4), o.read(a, fs[a]))


def subst(t, a):
    w = words(a)
    def cstr(x):
        t = TOCS.get(a) or TOCS[TS[min(bisect.bisect(TS, a), len(TS) - 1)]]
        p, = struct.unpack('>I', o.read(t + ((x & 0xffff ^ 0x8000) - 0x8000), 4))
        q = o.read(p, 200).split(b'\0')[0]
        return '"%s"' % ''.join(chr(c) if 32 <= c < 127 and c not in b'"\\?' else '\\%03o' % c for c in q)
    def f(m):
        k, n = m.group(1), int(m.group(2) or 0)
        if k == 'A': return '%08x' % a
        if k == 'S': return cstr([x for x in w if x >> 16 in range(0x8002, 0x8400, 0x20)][n])
        x = w[n]
        if k == 'u': return str(x & 0xffff)
        if k == 's': return str((x >> 11) & 31)
        if k == 'v': return ''.join('virtual void v%d(); ' % j for j in range((x & 0xffff) // 4))
        if k == 'i': return str((x & 0xffff ^ 0x8000) - 0x8000)
        return '%08x' % (a + 4 * n + (((x & 0x3fffffc) ^ 0x2000000) - 0x2000000))
    return re.sub(r'@(?:(A)|([iusbvS])(\d+))', lambda m: f(re.match(r'(.)(.*)', (m.group(1) or m.group(2) + m.group(3)))), t)


CH = []


def expand(t, cap=20000):
    t = re.sub(r'^(@\{|)(?!extern)([a-zA-Z].*?\bfn_@A\(.*[^;])$', r'\1extern "C" \2', t, flags=re.M)
    parts = re.split(r'(@\{.*?@\}|//PERM\{\n.*?//\}\n)', t, flags=re.S)
    opts = []
    for p in parts:
        if p.startswith('@{'): opts.append(p[2:-2].split('@|'))
        elif p.startswith('//PERM{'):
            ls = p.split('\n')[1:-2]
            opts.append(['\n'.join(x) + '\n' for x in itertools.permutations(ls)])
        else: opts.append([p])
    out = [''.join(x) for x in itertools.islice(itertools.product(*opts), cap)]
    CH[:] = list(itertools.islice(itertools.product(*[range(len(q)) for q in opts if len(q) > 1]), cap))
    return out


def seq(ws, masks=None):
    r = []
    for i, x in enumerate(ws):
        op = x >> 26
        if op == 18: x &= 0xfc000003
        elif op == 16: x &= 0xffff0003
        elif masks and 4 * i in masks: x &= ~masks[4 * i][0]
        r.append(x)
    return r


def score(obj, a, alias):
    """(fuzzy, exact, distance, section, start, size, name)"""
    for name, section, start, size in obj.functions():
        if name == '.fn_%08x' % a or alias.get(name) == a:
            ours = obj.section_bytes(section)[start:start + size]
            mk = reloc_masks(obj, section, start, size)
            fz, ex = compare(ours, o.read(a, fs[a]), mk)
            wo = list(struct.unpack('>%dI' % (size // 4), ours)); wt = list(words(a))
            if len(wo) == len(wt):                      # mask relocated words on both sides
                for k, v in mk.items(): wt[k // 4] &= ~v[0]
                ws = seq(wo, mk)
            else:
                ws = seq(wo, mk); wt = [x & 0xffff0000 if x >> 26 in (32, 58) and (x >> 16) & 31 == 2 else x for x in wt]
            d = 1 - SequenceMatcher(None, ws, seq(wt), autojunk=False).ratio()
            return fz, ex, 0 if ex else d, section, start, size, name
    return 0, False, 1, 0, 0, 0, ''


def aliases(t):
    return {s: int(a, 16) for s, a in re.findall(r'^// as (\S+) ([0-9a-f]{8})$', t, re.M)}


def show(path_obj, name, a):
    A = instructions(objdump(['-D', f'--start-address={a:#x}', f'--stop-address={a + fs[a]:#x}', 'orig/EBOOT.elf']))
    text = objdump(['-dr', path_obj])
    b = re.search(rf'^[0-9a-f]+ <{re.escape(name)}>:\n(.*?)(?:\n\n|\Z)', text, re.S | re.M)
    B = instructions(b.group(1)) if b else []
    def n(x):
        t = re.sub(r'\s*#.*', '', x[1]).strip()
        t = re.sub(r'-?\d+\(r2\).*', 'TOC', t)
        return re.sub(r'\s+', ' ', re.sub(r'^(b\S*)(\s+cr\d,|\s+)?(0x)?[0-9a-f]*( <.*)?$', r'\1 \2', t)).strip(' ,')
    ha = set(re.findall(r'addis\s+(r\d+),r13,', '\n'.join(x[1] for x in A)))    # initial-exec TLS, relaxed by the linker (check.py: relax_tls)
    def tls(x, ours):
        t = x[1]
        if ours and 'GOT_TPREL' in t: t = re.sub(r'(?:lwz|ld)\s+(r\d+),.*', r'addis \1,r13,0', t)
        if ours and '<TLS' in t: t = re.sub(r'add\s+(r\d+),(r\d+),r13.*', r'addi \1,\2,TLS', t)
        m = None if ours else re.match(r'\s*addi\s+(r\d+),(r\d+),-(\d+)', t)
        if m and m[2] in ha and int(m[3]) > 20000: t = f'addi {m[1]},{m[2]},TLS'
        return (x[0], t)
    L, M = [n(tls(x, 0)) for x in A], [n(tls(x, 1)) for x in B]
    L = ['nop' if x == 'ld r2,40(r1)' and L[i - 1] == 'bl' else x for i, x in enumerate(L)]     # a linker stub was called
    for op, i, j, k, l in SequenceMatcher(None, L, M, autojunk=False).get_opcodes():
        if op == 'equal':
            for q in range(i, j):
                print('  %3d %s' % (q, L[q])) if j - i <= 6 or q in (i, i + 1, j - 1, j - 2) else (print('      ...') if q == i + 2 else 0)
        else:
            for q in range(max(j - i, l - k)):
                print('* %3s %-36s | %s' % (i + q if i + q < j else '', L[i + q] if i + q < j else '', M[k + q] if k + q < l else ''))


def GAME(src): return re.search(r'^// game$', src, re.M)


def main():
    args = sys.argv[1:]
    for p in [x for x in args if x.endswith('.cpp')]:
        one(p, args)


def one(p, args):
    src = Path(p).read_text()
    m = re.search(r'^// flags: (.*)$', src, re.M)
    flags = [x for x in args if re.match(r'-[Ofm]\w', x)] or (m.group(1) if m else '-O2' if GAME(src) else HK).split()
    members = [int(x, 16) for l in re.findall(r'^// for: (.*)$', src, re.M) for x in l.split()]
    head, body = src.split('//BODY\n')
    head = re.sub(r'^// for: .*\n', '', head, flags=re.M)
    vs = expand(head + '//BODY\n' + body)
    a0 = members[0]
    if len(vs) > 1:
        try: texts = {i: subst(v.replace('//BODY\n', ''), a0) for i, v in enumerate(vs)}
        except (ValueError, UnicodeDecodeError, IndexError) as e: print(p, 'placeholder:', e); return
        res = compile_texts(texts, flags)
        rank = []
        for i, r in res.items():
            if isinstance(r, str): rank.append((2, 0, i, r)); continue
            s = score(Object(r), a0, aliases(texts[i])); rank.append((s[2], -s[0], i, ''))
        rank.sort()
        from collections import Counter
        print('   ', sorted(Counter(round(r[0], 3) for r in rank).items())[:8])
        print(p, len(vs), 'variants; best', [('%.3f' % r[0], '%.1f' % -r[1], CH[r[2]]) for r in rank[:5]])
        best = vs[rank[0][2]]
        if rank[0][0] == 0:
            Path(p).write_text(''.join(re.findall(r'^// for: .*\n', src, re.M)) + best)
        if rank[0][0] == 2 and rank[0][3]: print(rank[0][3][:1500]); return
    else: best = vs[0]
    head, body = best.split('//BODY\n')
    if '-1' in args: members = members[:1]
    texts = {a: subst(head + body, a) for a in members}
    res = compile_texts(texts, flags)
    ok, sc = [], {}
    for a in members:
        if isinstance(res[a], str): print('%08x ' % a, res[a][:1200]); return
        sc[a] = s = score(Object(res[a]), a, aliases(texts[a]))
        if s[1]: ok.append(a)
    print(Path(p).stem, '%d/%d match' % (len(ok), len(members)), ' '.join('%x:%.0f%%/%.3f' % (a, s[0], s[2]) for a, s in sc.items() if not s[1])[:600])
    bad = [a for a in members if a not in ok]
    if '-d' in args and bad:
        Path('build/try/tpl.o').write_bytes(res[bad[0]]); show('build/try/tpl.o', sc[bad[0]][6], bad[0])
    if '-i' in args and ok:
        name, PRE = Path(p).stem, '' if GAME(src) else 'hkt_'
        def put(n, t):
            sy = re.findall(r'^// as (\S+) ([0-9a-f]{8})$', t, re.M)
            t = re.sub(r'^// ((as|flags:) .*|game)\n', '', t, flags=re.M)
            (ROOT / 'src/game' / (n + '.cpp')).write_text(t, newline='\n')
            sp = ROOT / 'config/symbols.txt'; have = sp.read_text()
            loc = lambda s: f'src/game/{n}.cpp:{s}' if s.startswith('._Z41') else s   # a file-local symbol: mapped per file
            new = [f'{a} {loc(s)}' for s, a in sy if f'{a} {loc(s)}\n' not in have]
            if new: sp.write_text(have + '\n'.join(new) + '\n', newline='\n')
            fp = ROOT / 'config/flags.txt'; ft = fp.read_text(); line = f'src/game/{n}.cpp ' + ' '.join(flags)
            if line + '\n' not in ft and ' '.join(flags) != '-O2':
                ls = ft.split('\n'); k = max(i for i, l in enumerate(ls) if l.startswith('src/game/'))
                ls.insert(k + 1, line); fp.write_text('\n'.join(ls), newline='\n')
        hs = subst(head, ok[0])
        if '@' not in re.sub(r'//.*', '', head):
            whole = head + ''.join(subst(body, a) for a in ok)
            r = compile_texts({0: whole}, flags)[0]
            if not isinstance(r, str):
                ob = Object(r); al = aliases(whole)
                if all(score(ob, a, al)[1] for a in ok): put(PRE + name, whole); print('installed as one file'); return
            else: print(r[:300])
        for a in ok: put('%s%s_%08x' % (PRE, name, a), texts[a])
        print('installed as', len(ok), 'files')


if __name__ == "__main__": main()
