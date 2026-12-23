import f3; from f3 import *; import fam, chain
o=dict(F); F.clear()
for x in ('00c7c184','00c7b228'):
    F[x]=[]
    for l,s in sweep(x,[['Pn4@8','Pn64@16','Op@28']],maxx=3,alt=0):
        s=s.replace('struct Op { void* p;','struct Ob { void* p; void rel() { if (p) { fn_00b2decc(p); p = 0; } } };\nstruct Op { void* p;')
        i=s.index('Op m2;'); j=s.index('{',s.index('::~T()')) if 'struct T' in s[s.rfind('struct',0,i):i] else s.index('{}',i)
        for k,(ty,cl) in enumerate((('Oc','m2.rel();'),('Ob','rl(&m2);'),('Ob','m2.rel();'),('Oc','m2.rl();'),('Oe','m2.p.rel();'))):
            t=s[:i]+ty+' m2;'+s[i+6:j].replace('Op m2;','')+'{ '+cl+' }'+s[s.index('}',j)+1:]
            t=t.replace('struct stub_C {','struct Oc : Ob { void rl() { if (p) { fn_00b2decc(p); p = 0; } } };\nstruct Oe { Ob p; };\nstatic inline void rl(Ob* q) { if (q->p) { fn_00b2decc(q->p); q->p = 0; } }\nstruct stub_C {')
            F[x].append((l+str(k),t))
F['00b0be08']=[]
for k,b in enumerate(('d.rs(n); fn_00bc8580(d.p, s, d.n * 2);','d.rs(n); u32 m = n * 2; fn_00bc8580(d.p, s, m);','u32 m = n * 2; d.rs(n); fn_00bc8580(d.p, s, m);')):
  for l,s in o['00b0be08'][:6]:
    F['00b0be08']+=[(l+str(k),s.replace('d.rs(n); fn_00bc8580(d.p, s, n * 2);',b)),(l+str(k)+'m',re.sub(r'void f\(T\* t, int a, const void\* s, int n, long long k\)','void T::f(int a, const void* s, int n, long long k)',s.replace('d.rs(n); fn_00bc8580(d.p, s, n * 2);',b)).replace('Pn<u16> d; };','Pn<u16> d; void f(int, const void*, int, long long); };').replace('t->','').replace('a = a;','this->a = a;').replace('_Z1fP1TiPKvix','_ZN1T1fEiPKvix'))]
F['00b5a9e0']=[(l+'v%d'%k,s.replace('Bf() : n(0), p(0)',q)) for l,s in o['00b5a9e0'] for k,q in enumerate(('Bf() : p(0), n(0)','Bf() { p = 0; n = 0; }','Bf() { n = 0; p = 0; }'))]
F['00b5a9e0']=[(l+w,s.replace('extern void* gv;','struct Gv { void* q; }; extern Gv gv;').replace('fn_00b7fb54(gv,','fn_00b7fb54(gv.q,') if w else s) for l,s in F['00b5a9e0'] for w in ('','g')]
F['00b6602c']=[]
for k,(b,ex) in enumerate((('int n = a.n; if (n == 0) { if (t->m) { a.rs(t->m); n = a.n; } }','n'),('u32 n = a.n; if (n == 0) { n = t->m; a.rs(n); }','n'),('int n = a.n; if (n == 0) { n = t->m; if (n) a.rs(n); }','n'),('int n = a.n; if (n == 0) { a.rs(t->m); n = a.n; }','n'),('int n = a.n; if (!n) { a.rs(t->m); n = t->m; }','n'))):
    s=[s for l,s in o['00b6602c'] if l=='0aA'][0]
    F['00b6602c'].append((str(k),s.replace('if (a.n == 0) a.rs(t->m);',b).replace(', a.n)',', n)')))
if __name__=='__main__': main()
