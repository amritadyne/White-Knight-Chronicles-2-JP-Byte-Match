import itertools,re
W=lambda n,t:open(f'build/try/yx/00bf5754_{n}.cpp','w').write(t)
def rep(s,a,b):
    assert a in s,a
    return s.replace(a,b)
s=open('build/try/yw/00bf5754_E00.cpp').read()
i=s.index('        if (first != 0) { cache_entry* e = &base[first - 1];'); j=s.index('\n',i)+1; F=s[i:j]
B='fn_00bf5754(this, e->key, (u32)&e->value); e->value = none;'
L=[F,f'        cache_entry* e = entry_of(base, first); while (e != 0) {{ {B} if (e->next == 0) break; e = &base[e->next - 1]; }}\n',
f'        cache_entry* e = entry_of(base, first); while (e != 0) {{ {B} u16 i = e->next; if (i == 0) break; e = &base[i - 1]; }}\n',
f'        cache_entry* e = entry_of(base, first); if (e != 0) for (;;) {{ {B} if (e->next == 0) break; e = &base[e->next - 1]; if (e == 0) break; }}\n',
f'        for (cache_entry* e = entry_of(base, first); e != 0; e = &base[e->next - 1]) {{ {B} if (e->next == 0) break; }}\n',
f'        if (first != 0) for (cache_entry* e = &base[first - 1]; e != 0; e = &base[e->next - 1]) {{ {B} if (e->next == 0) break; }}\n',
f'        if (first != 0) {{ cache_entry* e = &base[first - 1]; if (e != 0) do {{ {B} if (e->next == 0) break; e = &base[e->next - 1]; }} while (e != 0); }}\n',
f'        for (u16 i = first; i != 0; ) {{ cache_entry* e = &base[i - 1]; if (e == 0) break; {B} i = e->next; }}\n',
f'        u16 i = first; while (i != 0) {{ cache_entry* e = entry_of(base, i); if (e == 0) break; {B} i = e->next; }}\n',
]
D='        u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;\n        while (lo <= hi) {\n            mid = lo + ((hi - lo) >> 1);'
D2=[D]
for a in ('        u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;\n','        u32 lo = 0;\n        u32 hi = count - 1;\n        int mid = 0;\n','        int mid = 0;\n        u32 lo = 0;\n        u32 hi = count - 1;\n','        int mid = 0;\n        u32 hi = count - 1;\n        u32 lo = 0;\n','        u32 mid = 0;\n        u32 hi = count - 1;\n        u32 lo = 0;\n'):
  for w in ('lo <= hi','hi >= lo'):
    for m in ('lo + ((hi - lo) >> 1)','((hi - lo) >> 1) + lo','lo + (hi - lo) / 2','(hi - lo) / 2 + lo'):
      D2.append(a+f'        while ({w}) {{\n            mid = {m};')
for n,l in enumerate(L): W(f'l{n}',rep(s,F,l))
for n,d in enumerate(D2): W(f'd{n}',rep(s,D,d))
