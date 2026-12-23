p='tools/forms.py'; s=open(p).read()
new=r'''def virtual_args(decls, code):
    """[(decls, code)]: a virtual call handed on the function's own parameters,
    which the lift left out because the callee is unknown: a1.. in their
    places, the last one or the one kept in l by its address
    (fn_00b13564: o->vf2(a1, a2, a3, &l))."""
    head = code.split('\n', 1)[0]
    params = re.findall(r'(\w+(?: ?\*)?) (a\d+)(?=[,)])', head)
    out = []
    for m in re.finditer(r'\(\((\w+)\*\)\(((?:[^()]|\([^()]*(?:\([^()]*\)[^()]*)*\))*)\)\)->(vf\d+)\(\)|\b(\w+)->(vf\d+)\(\)', code):
        cls, vf, at = m.group(1), m.group(3) or m.group(5), m.end() - 1
        if cls is None:
            t = re.search(rf'\b(\w+)\* {m.group(4)}\b', code)
            cls = t and t.group(1)
        i = next((i for i, d in enumerate(decls) if cls and re.match(rf'struct {cls} \{{', d) and re.search(rf'\b{vf}\((?:void)?\)', d)), None)
        if i is None or code.count(vf + '(') != 1:
            continue
        lists = []
        own = [(t.replace(' ', ''), v) for t, v in params[1:]]
        for k in range(1, len(own) + 1):
            lists.append([(t if t.endswith('*') is False or t == 'void*' else 'void*', f'({"void*" if t.endswith("*") else t})({v})') for t, v in own[:k]])
        l = re.search(r'(?m)^    \w+ (l\d*)(?:\[\d+\])?(?: __attribute__.*)?;$', code)
        if l:
            a = ('void*', f'(void*)((&{l.group(1)}))')
            more = [[*x[:-1], a] for x in lists] + [[*x, a] for x in lists] + [[a]]
            lists = more + lists
        for x in lists[:16]:
            d = list(decls)
            d[i] = re.sub(rf'\b{vf}\((?:void)?\)', f'{vf}({", ".join(t for t, _ in x)})', d[i], count=1)
            out.append((d, code[:at] + ', '.join(v for _, v in x) + code[at:]))
    return out[:30]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'virtual_args',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals virtual_args",1); open(p,'w').write(s)
def w(k,t): open(f'build/try/h16/{k}.cpp','w').write('#include "wkc2.h"\n'+t+'\n')
n=0
ST='struct M; static M* __attribute__((noinline)) stub_005366c4(int p0) { M* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }\n'
import itertools
for d in ('struct M { vec v[4]; };','struct M { vec a, b, c, d; };','struct M { u32 v[16]; } __attribute__((aligned(16)));','struct M { vec v[4]; M& operator=(const M& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; return *this; } };','struct M { vec v[4]; M& operator=(const M& o) { vec x = o.v[0], y = o.v[1], z = o.v[2], w = o.v[3]; v[0] = x; v[1] = y; v[2] = z; v[3] = w; return *this; } };'):
  for b in ('M* fn_005367b4(int a0, M* a1) { *a1 = *stub_005366c4(a0); return a1; }','void fn_005367b4(int a0, M* a1) { *a1 = *stub_005366c4(a0); }'):
    w(f'm{n:02d}',ST+d+'\nextern "C" '+b); n+=1
