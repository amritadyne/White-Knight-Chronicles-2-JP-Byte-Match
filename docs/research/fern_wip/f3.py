import f2; from f2 import *; import fam
o1=f2.o; o=dict(F); F.clear()
def alt(x,*fs):
    F[x]=[(l+'ABCDEFGH'[i],f(s)) for l,s in o[x] for i,f in enumerate(fs)]
I=lambda s:s
alt('00aee430',I,r(('T* t = new T; fn_00aecf9c(t, x); return t;','T* t = new T; void* y = x; fn_00aecf9c(t, y); return t;')),r(('T* f(','void* f(')),r(('T* t = new T; fn_00aecf9c(t, x); return t;','return new T(x);'),('T() :','T(void* x) :'),('{} virtual','{ fn_00aecf9c(this, x); } virtual')))
C.clear()
import itertools
F['00b0be08']=[(''.join(p),W+PF+'struct T { int z[4]; int a, b, c; Pn<u16> d; };\nstatic inline void g(Pn<u16>& d, const void* s, u32 n) { d.rs(n); fn_00bc8580(d.p, s, n * 2); }\nvoid f(T* t, int a, const void* s, int n, long long k) { if (k == 1) { '+' '.join({'a':'t->a = a;','b':'t->b = k;','c':'t->c = n;'}[c] for c in p)+' g(t->d, s, n); } }\n// as ._Z1fP1TiPKvix 00b0be08\n') for p in itertools.permutations('abc')]
F['00b0be08']+=[(l+'0',s.replace('void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p','void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; if (m) { p')) for l,s in F['00b0be08']]
AR='struct T : Bf { %s Ar<Op> c; T(const char* s); };\nT::T(const char* s) : Bf(s)%s {}\n// as ._ZN1TC1EPKc %s\n'
for x in ('00b21c38','00b22104'): F[x]=[('b',W+PF+AR%('','',x))]
for x in ('00b21d38','00b22204'): F[x]=[('b',W+PF+AR%('int a, b;',', a(0), b(0)',x)),('c',W+PF+AR%('int a, b;',', b(0), a(0)',x)),('d',W+PF+AR%('Bf a;','',x)),('e',W+PF+AR%('Pn<Rx*> a;','',x))]
for x in ('00b21c38','00b22104','00b21d38','00b22204'): F[x]+=[(l+'x',s.replace('Bf(const char* s) : n(0) { p = dup(s, n); }','Bf(const char* s) : n(0), p(dup(s, n)) {}')) for l,s in F[x]]
for x in ('00b15768','00b5a9e0'): alt(x,r(('struct L1 : stub_C { int z; Bf b;','struct stub_D : stub_C { int z; };\nstruct L1 : stub_D, Bf {')),r(('struct L1 : stub_C { int z; Bf b;','struct stub_D : stub_C { int z; };\nstruct L1 : stub_D, Bf {'),('Bf() : n(0), p(0)','Bf() : p(0), n(0)')),r(('struct stub_C { stub_C(); ','struct stub_C { stub_C(); int zz; '),('struct L1 : stub_C { int z; Bf b;','struct L1 : stub_C, Bf {')))
alt('00b6602c',r(('It(Kt<64>* q, Rx* t)','It(Kt<64>* q, Rx* t, int m)'),('It(Kt<64>* q, Rx* const& t)','It(Kt<64>* q, Rx* const& t, int m)'),('k(0)','k(m)'),('(Rx* const&)t)','(Rx* const&)t, a.n)'),('(Rx*)t)','(Rx*)t, a.n)')))
F['00c7c184']=[];F['00c7b228']=[]
import chain
for x in ('00c7c184','00c7b228'):
    for l,s in sweep(x,[['Pn4@8','Pn64@16'],['Op@28']],maxx=1,alt=0)+sweep(x,[['Pn4@8','Pn64@16','Op@28']],maxx=2,alt=0):
        t=re.sub(r'int z0\[1\]; Op m0;','int z0[1];',s)
        t=re.sub(r'struct (\w+) : (\w+) \{ int z0\[1\];',r'struct Z_ : \2 { int zz; };\nstruct \1 : Z_, Op {',t,count=1)
        if t!=s and 'Op {' in t: F[x].append((l,t))
        u=re.sub(r'struct (\w+) : (\w+) \{ Pn<4> m0; Pn<64> m1; int z2\[1\]; Op m2;',r'struct Z_ : \2 { Pn<4> m0; Pn<64> m1; int zz; };\nstruct \1 : Z_, Op {',s)
        if u!=s: F[x].append((l+'u',u)); F[x].append((l+'w',u.replace('virtual ~Z_','').replace('int zz; };','int zz; virtual ~Z_() {} };')))
if __name__=='__main__': main()
