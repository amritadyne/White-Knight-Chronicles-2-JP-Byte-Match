import f1; from f1 import *; import fam
o=dict(F); F.clear()
RC=PF.replace('Op(Rx* q) : p(q)','Op(Rx* const& q) : p(q)')
def alt(x,*fs):
    F[x]=[(l+'abcdefgh'[i],f(s)) for l,s in o[x] for i,f in enumerate(fs)]
r=lambda *p:(lambda s:__import__('functools').reduce(lambda a,b:a.replace(*b),p,s))
cr=('Op(Rx* q) : p(q)','Op(Rx* const& q) : p(q)')
alt('00b64a9c',r(cr,('Rx* t) :','Rx* const& t) :'),('(Rx*)t','(Rx* const&)t')),r(cr,('Rx* t) :','Rx* const& t) :'),('(Rx*)t','(Rx* const&)t'),('It(t->d + i,','It(&t->d[i],')),r(cr,('Rx* t) :','Rx* const& t) :'),('(Rx*)t','(Rx* const&)t'),('It f(T* t, int i) {','struct M { int z[4]; Kt<48>* d; It at(int i) { return It(d + i, (Rx* const&)*(M* const*)&t0); } };\nIt f(T* t, int i) {')))
F['00b4b1f4']=[('s%d%d'%(i,j),W+PF+'struct L1 : stub_C { %svirtual ~L1() {} };\n%sstruct T : %s { %sT() {} virtual ~T(); };\nT* f() { return new T; }\n// as ._Z1fv 00b4b1f4\n'%(('int z; ' if i==0 else ''),('struct L2 : L1 { virtual ~L2() {} };\n' if j else ''),'L2' if j else 'L1','int z; ' if i else '')) for i in (0,1) for j in (0,1)]
alt('00aed21c',r(('u8 b','bool b'),('b = 0','b = false'),('b(0)','b(false)')))
alt('00aee430',r(('u8 b','bool b'),('T* f(void* x)','T* f(void*, void* x)'),('_Z1fPv','_Z1fPvS_')))
for x in ('00aee4d8','00aee590'): alt(x,r(('fn_00c60fb0(t->l[t->i].a, Op(p));','L& e = t->l[t->i]; Op h(p); fn_00c60fb0(e.a, h);')),r(('struct T { ','struct T { L* e() { L* q = l; return q + i; } '),('t->l[t->i].a','t->e()->a'),('l[i].a','t->e()->a')),r(('int i; int y[3]; L* l;','u32 i; int y[3]; L* l;')),r(('t->l[t->i].a','(*(&t->l))[t->i].a')))
B='struct T { void* p; int n; T(const void* s, int m); };\n'
F['00b234b8']=[(str(k),W+PF+B+'T::T(const void* s, int m) { '+b+' }\n// as ._ZN1TC1EPKvi 00b234b8\n') for k,b in enumerate((
 'if (s && m) { u32 k = m; if (k < 16) k = 16; p = fn_00b2e4dc(k, 16); n = k; fn_00bc8580(p, s, k); }',
 'if (s == 0 || m == 0) return; u32 k = (u32)m < 16 ? 16 : m; void* q = fn_00b2e4dc(k, 16); n = k; p = q; fn_00bc8580(q, s, k);',
 'if (s && m) { m = (u32)m < 16 ? 16 : m; void* q = fn_00b2e4dc(m, 16); p = q; n = m; fn_00bc8580(q, s, m); }',
 'if (s && m) { m = (u32)m > 15 ? m : 16; void* q = fn_00b2e4dc(m, 16); n = m; p = q; fn_00bc8580(q, s, m); }'))]
alt('00b0bf0c',r(('t->a.rs(n); return t->a.p;','Pn<Kt<16> >& a = t->a; a.rs(n); return a.p;')),r(('struct T { int z[16]; Pn<Kt<16> > a; };','struct T { int z[16]; Pn<Kt<16> > a; void* g(u32 n) { a.rs(n); return a.p; } };'),('t->a.rs(n); return t->a.p;','return t->g(n);')),r(('void* f(T* t, u32 n) { t->a.rs(n); return t->a.p; }','static inline void* g(Pn<Kt<16> >& a, u32 n) { a.rs(n); return a.p; }\nvoid* f(T* t, u32 n) { return g(t->a, n); }')))
alt('00b0be08',r(('t->d.rs(n); fn_00bc8580(t->d.p, s, n * 2);','Pn<u16>& d = t->d; d.rs(n); fn_00bc8580(d.p, s, n * 2);')),r(('if (k','Pn<u16>& d = t->d; if (k'),('t->d.rs(n); fn_00bc8580(t->d.p, s, n * 2);','d.rs(n); fn_00bc8580(d.p, s, n * 2);')),r(('t->a = a; t->b = k; t->c = n; t->d.rs(n); fn_00bc8580(t->d.p, s, n * 2);','t->b = k; t->c = n; t->a = a; g(t->d, s, n);'),('void f(','static inline void g(Pn<u16>& d, const void* s, u32 n) { d.rs(n); fn_00bc8580(d.p, s, n * 2); }\nvoid f(')))
o['00afe0cc']+=[('s',o['00afe0cc'][0][1].replace('f(T* t, const Op& x, const Op& y)','f(T* t, Op* x, Op* y)').replace('t->a = x; t->b = y;','t->a = *x; t->b = *y;').replace('RK2OpS3_','P2OpS2_')),('m',o['00afe0cc'][0][1].replace('Op a, b; }','Op a, b; void f(const Op& x, const Op& y); }').replace('void f(T* t, const Op& x, const Op& y) { t->a = x; t->b = y; }','void T::f(const Op& x, const Op& y) { a = x; b = y; }').replace('_Z1fP1TRK2OpS3_','_ZN1T1fERK2OpS2_'))]
F['00afe0cc']=[(l,s) for l,s in o['00afe0cc']]+[(l+'c',s.replace('Op& operator=(const Op& o) {','void operator=(const Op& o) {').replace(' return *this; } };',' } };')) for l,s in o['00afe0cc']]
BS=('struct Bf { u32 n; char* p; Bf()','struct Bz { u32 n; Bz() : n(0) {} };\nstruct Bf : Bz { char* p; Bf()')
for x in ('00b21d38','00b22204','00b21c38','00b22104'): alt(x,r(BS,('Bf() : n(0), p(0)','Bf() : p(0)'),('Bf(const char* s) : n(0) {','Bf(const char* s) {')),
  r(('p = dup(s, n); }','init(s); } void init(const char* s) { p = dup(s, n); }')),r(BS,('Bf() : n(0), p(0)','Bf() : p(0)'),('Bf(const char* s) : n(0) { p = dup(s, n);','Bf(const char* s) { char* q = 0; if (s) { int m = fn_00bc8710(s) + 1; q = (char*)fn_00b2e4dc(m, 8); if (q) { n = m; fn_00bc87a0(q, s); } } p = q;')))
for x in ('00b15768','00b5a9e0'): alt(x,r(('T* f(void* x','T* f(void*, void* x'),('_Z1fPvS_','_Z1fPvS_S_')))
rf=lambda K:r(cr,('Rx* t) :','Rx* const& t) :'),('(Rx*)t','(Rx* const&)t'),('if (t->a.n == 0) t->a.rs(t->m);','Pn<%s>& a = t->a; if (a.n == 0) a.rs(t->m);'%K),('It(t->a.p','It(a.p'))
alt('00b6602c',rf('Kt<64> '),r(('if (t->a.n == 0) t->a.rs(t->m);','Pn<Kt<64> >& a = t->a; if (a.n == 0) a.rs(t->m);')))
for x in ('00b65194','00b6610c','00b65090'): alt(x,rf('K'),r(('if (t->a.n == 0) t->a.rs(t->m);','Pn<K>& a = t->a; if (a.n == 0) a.rs(t->m);')))
if __name__=='__main__': main()
