import re,itertools,json,glob
W=lambda n,t:open(f'build/try/yt/00bf5754_{n}.cpp','w').write(t)
def rep(s,a,b):
    assert a in s,a
    return s.replace(a,b)
def fix(s):
    s=rep(s,'int fn_00bf5274(cache* s, int group, int n,','int fn_00bf5274(cache* s, int group, u32 n,')
    return rep(s,'{ free.last = 0; free.first = 0; }','{ free.first = 0; free.last = 0; }')
F='''        cache_entry* e = entry_of(base, first);
        if (e != 0) for (;;) {
            fn_00bf5754(this, e->key, (u32)&e->value);
            e->value = none;
            e = entry_of(base, e->next);
            if (e == 0) break;
        }
'''
B='fn_00bf5754(this, e->key, (u32)&e->value); e->value = none;'
L=[F,f'        for (cache_entry* e = entry_of(base, first); e != 0; e = entry_of(base, e->next)) {{ {B} }}\n',
f'        cache_entry* e = entry_of(base, first); while (e != 0) {{ {B} e = entry_of(base, e->next); }}\n',
f'        u16 i = first; while (i != 0) {{ cache_entry* e = &base[i - 1]; if (e == 0) break; {B} i = e->next; }}\n',
f'        cache_entry* e = first != 0 ? &base[first - 1] : 0; while (e) {{ {B} u16 i = e->next; e = i != 0 ? &base[i - 1] : 0; }}\n',
f'        cache_entry* e = entry_of(base, first); do {{ if (e == 0) break; {B} e = entry_of(base, e->next); }} while (true);\n',
f'        if (first != 0) {{ cache_entry* e = &base[first - 1]; while (e != 0) {{ {B} if (e->next == 0) break; e = &base[e->next - 1]; }} }}\n',
f'        for (cache_entry* e = entry_of(base, first), *q; e != 0; e = q) {{ {B} q = entry_of(base, e->next); }}\n',
f'        if (first != 0) for (cache_entry* e = entry_of(base, first); e != 0; e = entry_of(base, e->next)) {{ {B} }}\n',
f'        if (first == 0) goto done; {{ cache_entry* e = entry_of(base, first); while (e != 0) {{ {B} e = entry_of(base, e->next); }} }} done:\n',
]
b=fix(open('build/try/yr/00bf5754_a50.cpp').read())
R=[('        if (!(u8)fn_00bf5274(this, group, n, resource_ref(none), grows)) return;\n        if (n == 0) return;\n','')]
for i,l in enumerate(L):
    W(f'l{i}',rep(b,F,l))
    t=rep(b,F,l); q=R[0][0]
    # nested if
    x=t.index(q); y=t.index('        if (base != 0) fn_0002b8ec',x)
    W(f'm{i}',t[:x]+'        if ((u8)fn_00bf5274(this, group, n, resource_ref(none), grows) && n != 0) {\n'+t[x+len(q):y]+t[y:].replace('\n','\n        }\n',1))
for f in glob.glob('build/try/yr/*_a*.cpp'):
    W(f[-7:-4],fix(open(f).read()))
