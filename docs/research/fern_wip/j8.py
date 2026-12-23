import j7; from j7 import *
o=dict(F); F.clear()
LA='extern "C" void fn_00aeba40(void*, void*);\n'
F['00aec3b8']=[(l,s.replace(LA,nt('void','fn_00aeba40','void*, void*'))) for l,s in o['00aec3b8']]
for l,s in o['00aec1b4']:
    s=s.replace(LA,nt('void','fn_00aeba40','void*, void*'))
    for q in itertools.permutations(('n = 0;','d = 0;','cap = 0;')):
        t=s.replace('n = 0; d = 0; cap = 0;',' '.join(q))
        F.setdefault('00aec1b4',[]).append((l+q[0][0]+q[1][0],t))
        F['00aec1b4'].append((l+q[0][0]+q[1][0]+'o',s.replace('fn_00b2e380(d, cap * sizeof(T)); n = 0; d = 0; cap = 0; }','fn_00b2e380(d, cap * sizeof(T)); } '+' '.join(q))))
D0='~Bf() {'
import re
bf=re.search(r'struct Bf \{.*?\n',PF)[0]
print(bf)
DS=['if (p && n) fn_00b2e380(p, n); n = 0; p = 0;','if (p && n) fn_00b2e380(p, n); p = 0; n = 0;','char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0;','char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0;']
def dts(s):
    for i,d in enumerate(DS):
        yield str(i),re.sub(r'~Bf\(\) \{.*?\}',lambda m:'~Bf() { '+d+' }',s,1)
        yield str(i)+'a',re.sub(r'struct Bf \{ u32 n;','struct Al_ { u32 n; ~Al_() { n = 0; } };\nstruct Bf : Al_ {',re.sub(r'~Bf\(\) \{.*?\}',lambda m:'~Bf() { '+d+' }',s,1),1).replace('n(0), p(0)','p(0)')
R1='struct LL2 : LL { u32 add(void* x) { fn_00c796f0(this, stub_S(x)); return n - 1; } };\n'
for b in ('struct T { int z[5]; LL l; };\nu32 f(T* t, void* x) { LL& l = t->l; fn_00c796f0(&l, stub_S(x)); return l.n - 1; }\n// as ._Z1fP1TPv 00b25918\n',R1+'struct T { int z[5]; LL2 l; };\nu32 f(T* t, void* x) { return t->l.add(x); }\n// as ._Z1fP1TPv 00b25918\n'):
    for l,t in dts(W+PF+SX+b): F.setdefault('00b25918',[]).append((l,t))
for x in ('00b25aa8','00b25550','00b24724'):
    for l,s in o[x]:
        s=s.replace('Bf a; Bf q };','Bf a; Bf q; };').replace('Bf a, q };','Bf a, q; };')
        if x=='00b25aa8':
            for m,t in dts(s): F.setdefault(x,[]).append((l+m,t.replace('\nint f(','\nint f('))); F[x].append((l+m+'u',t.replace('G* g = p->g->d[p->i]; fn_00c796f0(&g->l, stub_S(x)); p->j = g->l.n - 1;','G* g = p->g->d[p->i]; p->j = g->l.add(x);').replace('LL l;','LL2 l;').replace('struct E { u8',R1+'struct E { u8')))
        else: F.setdefault(x,[]).append((l,s))
F['00b2446c']=[(l,s.replace('struct stub_X {','extern "C" void* fn_00bc8b30(u32);\nstruct stub_X {')) for l,s in o['00b2446c']]
F['00b2e890']=[('%s%d'%(l,i),re.sub(r'K\* k = &gk.k\[i\];',lambda m:r,s)) for l,s in o['00b2e890'] for i,r in enumerate(('K* k = &gk.k[i];','K* k = gk.k; k += i;','K* k = gk.k + i;'))]
F['00b256b8']=[(l,s.replace(': stub_D, Bs {',': S8, Bs {').replace(': stub_D {',': S8 {').replace('struct Al {','struct S8 : stub_C { int z; };\nstruct Al {')) for l,s in o['00b256b8']]
if __name__=='__main__': main()
