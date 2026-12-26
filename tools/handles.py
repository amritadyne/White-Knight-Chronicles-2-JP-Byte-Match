"""Pool handles: fn_0002b48c(tag) returns a 12-byte struct by value and the
allocator's functions (fn_0002b8ec frees, fn_0002b9a0 allocates, fn_0002baf8
and others) take it by value. The lifter writes the copies word by word in a
raw frame; versions() gives the source instead: a local handle, the call
passed straight on, or passed to an inline wrapper with the handle by const
reference and the freed pointer by reference (fn_0006ae5c, exact with
`inline void Free(const K& k, void*& p, u32 n)`: that is what puts a second
copy in the frame and loads the pointer before copying the handle).
forms.relifts offers them to beam.py (WKC2_BEAM_START=handles)."""
import re

from lift import callee_name
from permute import _args_at, voided

KD = 'struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };'

def canon(code):
    'every use of the frame as @T:N@ (value) or @&:N@ (address)'
    m = re.search(r'(?m)^ +(?:char l\[(\d+)\][^\n]*|unk_[0-9a-f]{8}_l l);\n', code)
    if not m: return None
    c = code
    c = re.sub(r'\(\(char\*\)&l \+ (\d+)\)', r'@&:\1@', c)
    c = re.sub(r'FIELD\(([\w ]+\*?), &l, (\d+)\)', r'@\1:\2@', c)
    c = re.sub(r'\(&l\.f_([0-9a-f]+)\)', lambda x: '@&:%d@' % int(x[1], 16), c)
    c = re.sub(r'\(&l\)->f_([0-9a-f]+)|\bl\.f_([0-9a-f]+)', lambda x: '@v:%d@' % int(x[1] or x[2], 16), c)
    c = re.sub(r'\(void\*\)\(\(&l\)\)|\(void\*\)\(&l\)|\(void\*\)\(\(char\*\)&l\)', '(void*)(@&:0@)', c)
    # single temporaries read from the frame
    for t in re.findall(r'(?m)^ +([vt]\d+) = \([\w*]+\)\(?@[\w*]+:\d+@\)?;$', c):
        if len(re.findall(r'(?m)^ +%s = ' % t, c)) == 1:
            x = re.search(r'(?m)^ +%s = \([\w*]+\)\(?(@[\w*]+:\d+@)\)?;\n' % t, c)
            rest = re.sub(r'\b%s\b' % t, x[1], c[:x.start()] + c[x.end():])
            c = re.sub(r'(?m)^ +[\w*]+ %s;\n' % re.escape(x[1]), '', rest)
    return c

MK = re.compile(r'(?m)^( +)(?:t\d+ = )?(fn_0002b48c)\(\(void\*\)\(\(?@&:(\d+)@\)?\)(?:, ([^\n]*))?\);\n')
HI = r'\(u64\)\(\(\(unsigned long long\)\(0\) & 0xffffffffULL\) \| \(\(\(unsigned long long\)\(@[\w*]+:(\d+)@\) << 32\) & 0xffffffff00000000ULL\)\)'
LO = r'\(u64\)\(@u?\w+:(\d+)@\)'
LO2 = r'\(u64\)\(\(unsigned long long\)\(@\w+:(\d+)@\) \| \(unsigned long long\)\(\(unsigned long long\)\(@\w+:(\d+)@\) << 32\)\)'
USE = re.compile(r'(?:%s|%s), %s' % (LO, LO2, HI))

def forms(code, calls):
    c = canon(code)
    if c is None: return 'no frame'
    makers = list(MK.finditer(c))
    if not makers: return 'no maker'
    at = {}
    for m in makers: at.setdefault(int(m[3]), []).append(m)
    # copies  @:B@ = @:M@
    cp = {}
    def copy(m):
        cp[int(m[1])] = int(m[2]); return ''
    c1 = re.sub(r'(?m)^ +@[\w*]+:(\d+)@ = \([\w*]+\)\(?@[\w*]+:(\d+)@\)?;\n', copy, c)
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    c2 = dict(calls)
    if names.get('fn_0002b48c') not in calls: return 'no maker decl'
    out = []
    uses = list(USE.finditer(c1))
    if not uses: return 'no use'
    n = 0; new = c1
    def rep(m):
        base = int(m[1] if m[1] is not None else m[3]); hi = int(m[4])
        src = cp.get(base, base)
        if src not in at or hi not in (src + 8, base + 8): return '@BAD@'
        return '@K:%d@' % src
    new = USE.sub(rep, c1)
    if '@BAD@' in new: return 'bad use'
    taken = set()
    for m in re.finditer(r'\b((?:fn|stub)_[0-9a-f]{8}\w*)\(', new):
        if m[1] not in names: continue
        args = _args_at(new, m.end() - 1)
        for i, (s, e) in enumerate(args or []):
            if re.fullmatch(r'\s*@K:\d+@', new[s:e]):
                k = names[m[1]]; r, ty, loc = c2[k]
                if (k, i) in taken: continue
                if len(ty) < i + 2 or ty[i] != 'u64': return 'types'
                taken.add((k, i)); c2[k] = (r, type(ty)(list(ty[:i]) + ['bv_ret_s12'] + list(ty[i + 2:])), loc)
    mk = names['fn_0002b48c']; r, ty, loc = calls[mk]
    c2[mk] = ('bv_ret_s12', type(ty)(list(ty[1:])), loc)
    if re.search(r'@(?!K:)[&\w*]+:\d+@', MK.sub('', new)): left = True
    else: left = False
    def done(x):
        x = re.sub(r'(?m)^ +(?:char l\[\d+\][^\n]*|unk_[0-9a-f]{8}_l l);\n', '', x, count=1) if not left else x
        return x
    # 'copy' form: a local at each maker
    seen = {}
    def mloc(m):
        k = int(m[3]); first = k not in seen; seen[k] = 1
        return '%s%sk%d = fn_0002b48c(%s);\n' % (m[1], 'bv_ret_s12 ' if len(at[k]) == 1 else '', k, m[4] or '')
    a = MK.sub(mloc, new)
    def fix(x, direct=False):
        x = re.sub(r'@K:(\d+)@', r'k\1', x)
        def fld(m):
            t, o = m[1], int(m[2])
            for b in at:
                if t == '&' and direct: return '0'
                if b <= o < b + 12: return '(&k%d)' % b if t == '&' else 'k%d.f_%x' % (b, o - b)
            return ('((char*)&l + %d)' % o) if t == '&' else 'FIELD(%s, &l, %d)' % ('u32' if t == 'v' else t, o)
        return re.sub(r'@([&\w*]+):(\d+)@', fld, x)
    multi = [k for k in at if len(at[k]) > 1]
    if multi:
        i = a.index('{\n') + 2
        a = a[:i] + ''.join('    bv_ret_s12 k%d;\n' % k for k in multi) + a[i:]
    va = done(fix(a)); 
    if left and re.search(r'&l\b', va) is None: va = re.sub(r'(?m)^ +(?:char l\[\d+\][^\n]*|unk_[0-9a-f]{8}_l l);\n', '', va, count=1)
    out.append(('local', va, c2))
    # 'direct' form
    d, ok = new, True
    for m in list(MK.finditer(new))[::-1]:
        k = '@K:%s@' % m[3]; j = d.find(k, m.end())
        if j < 0: ok = False; break
        d = d[:m.start()] + d[m.end():j] + 'fn_0002b48c(%s)' % (m[4] or '') + d[j + len(k):]
    if ok and '@K:' not in d:
        d = done(fix(d, True)); out.append(('direct', d, c2))
    return out

def wraps(code, calls):
    'inline wrappers taking the handle by const reference (and a freed pointer by reference)'
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    out = []
    for mode in range(6):
        ref, byval, clear = mode % 3 == 0, mode % 3 == 2, mode >= 3
        new, defs, pos, n = code, {}, 0, 0
        while True:
            m = re.compile(r'\b(fn_[0-9a-f]{8})\((?=.*fn_0002b48c\()').search(new, pos)
            if not m: break
            pos = m.end()
            if m[1] == 'fn_0002b48c' or m[1] not in names: continue
            args = _args_at(new, m.end() - 1)
            if not args: continue
            A = [new[s:e].strip() for s, e in args]
            i = next((i for i, x in enumerate(A) if x.startswith('fn_0002b48c(')), None)
            if i is None: continue
            r, ty, loc = calls[names[m[1]]]
            ps, end = [], args[-1][1]
            for j, t in enumerate(ty_list(ty, i)):
                if j == i: ps.append('bv_ret_s12 p%d' % j if byval else 'const bv_ret_s12& p%d' % j)
                else:
                    lv = re.fullmatch(r'\((?:void\*|u32|int|\w+\*)\)\(*((?:\(int\))?(?:a\d+|v\d+|t\d+|\(&\w+\))->[\w>.-]+(?:\[\d+\])?)\)*', A[j])
                    if ref and m[1] in ('fn_0002b8ec', 'fn_00c13090', 'fn_00c1590c', 'fn_00c15894', 'fn_00c1581c') and lv and t in ('void*', 'u32') and j == i + 1:
                        A[j] = '*(void**)&%s' % lv[1].replace('(int)', ''); ps.append('void*& p%d' % j)
                    else: ps.append('%s p%d' % (t, j))
            if len(ps) != len(A): return out
            key = 'w_%s%s' % (m[1][3:], 'r' if any('*&' in x for x in ps) else '')
            defs[key] = 'static inline %s %s(%s) { %s%s(%s); }' % (r, key, ', '.join(ps), '' if r == 'void' else 'return ', m[1], ', '.join(('(%s)p%d' % (ty_list(ty, i)[j], j)) if '*&' in x else 'p%d' % j for j, x in enumerate(ps)))
            new = new[:m.start()] + key + '(' + ', '.join(A) + new[end:]
            pos = m.start() + len(key) + 1; n += 1
        if n and new not in [o[1] for o in out]: out.append((list(defs.values()), new, 'w%d' % mode))
    return out
def ty_list(ty, i): return list(ty)

def types(code, calls, cap=24):
    'other parameter types of the external callees'
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    for nm, i, t in (('fn_0002b8ec', 1, 'void*'), ('fn_0002b8ec', 2, 'u32'), ('fn_0002b9a0', 1, 'u32'), ('fn_0002baf8', 0, 'u32'), ('fn_00041b4c', 0, 'void*')):
        k = names.get(nm)
        if k is None or len(calls[k][1]) <= i: continue
        r, ty, loc = calls[k]; new, pos = code, 0
        if ty[i] == t: continue
        for _ in range(20):
            m = re.compile(r'\b%s\(' % nm).search(new, pos)
            if not m: break
            pos = m.end(); args = _args_at(new, m.end() - 1)
            if not args or len(args) <= i: continue
            s, e = args[i]; a = new[s:e].strip(); a = re.sub(r'^\((?:void\*|int|u32|\w+\*)\)', '', a)
            new = new[:s] + (' ' if i else '') + '(%s)%s' % (t, a) + new[e:]
        c2 = dict(calls); l = list(ty); l[i] = t; c2[k] = (r, type(ty)(l), loc)
        code, calls = new, c2
    return code, calls


def versions(decls, code, calls):
    """[(name, (decls, code, calls))]"""
    if 'fn_0002b48c' not in code:
        return []
    fs = forms(code, calls)
    if isinstance(fs, str):
        return []
    out, seen = [], set()
    for n, c, k in fs:
        vs = [('', c)]
        w = voided(c)
        if w:                                      # v = <leftover>: never read in the void version
            for v in set(re.findall(r'(?m)^ +\w+ (v\d+);$', w)):
                if len(re.findall(r'\b%s\b' % v, w)) == 1 + len(re.findall(r'(?m)^ +%s = ' % v, w)):
                    w = re.sub(r'(?m)^ +(?:\w+ )?%s(?: = .*)?;\n' % v, '', w)
            vs.append(('_void', w))
        for tn, c1 in vs:
            for un, (c2, k2) in (('', (c1, k)), ('_types', types(c1, k))):
                got = [([], c2, '')] + (wraps(c2, k2) if n == 'direct' else [])
                for dd, c3, wn in got:
                    key = (c3, tuple(dd), str(k2))
                    if key not in seen and '@' not in c3:
                        seen.add(key)
                        out.append((f'handles_{n}{tn}{un}{"_" + wn if wn else ""}', ([KD] + dd + list(decls), c3, k2)))
    return out
