import ch11; from ch11 import *
o=dict(C); C.clear()
i=0
for x in ('00b653c0','00b65b20','00b658a4','00b65624'):
    C[x]=[]
    for l,s in o[x]:
        C[x].append((l,s.replace('(Rx*)t','(Rx*)(int)t')))
        C[x].append((l+'v',s.replace('(Rx*)t','(Rx*)t').replace('a(t->n)','a(gn(t))').replace('T::T(Tb*','static inline u32 gn(const volatile Tb* t) { return t->n; }\nT::T(Tb*')))
z=o['00b24f4c'][0][1]
E1=z[z.index('~Ar() {'):z.index('\n',z.index('~Ar() {'))]
for x in ('00b24f4c','00b25138'):
    s=z.replace('00b24f4c',x)
    C[x]=[(str(k),s.replace(E1,b)) for k,b in enumerate((
     '~Ar() { if (d) { for (u32 i = 0; i < n; i++) ((Op*)d)[i].~Op(); fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };',
     '~Ar() { if (d) { for (u32 i = 0; n > i; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };',
     '~Ar() { if (d) { for (u32 i = 0; i < n; ++i) { T** e = d + i; if (*e) { fn_00b2decc(*e); *e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };',
     '~Ar() { clr(); } void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };',
     '~Ar() { if (d) { for (u32 i = 0; i < n; i++) { Op& e = d[i]; e.~Op(); } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };'))]
    C[x][-1]=('op',C[x][-1][1].replace('T** d;','Op* d;').replace('T** q = (T**)','Op* q = (Op*)'))
    C[x].append(('op2',C[x][-1][1].replace('Op& e = d[i]; e.~Op();','d[i].~Op();')))
t=o['00b5159c'][1][1]; i=t.index('void rs('); j=t.index('void cp(')
C['00b5159c']=[(l,s.replace('a.rs(n);',' ').replace('v) {','v), a(n) {')) for l,s in o['00b5159c']]+[(l+'z',s.replace('struct S8 { u16','struct S8 { s16').replace('u32 n;','int n;')) for l,s in o['00b5159c']]
if __name__=='__main__':
    run({k:v for k,v in C.items() if len(sys.argv)<2 or k in sys.argv[1:]},60)
