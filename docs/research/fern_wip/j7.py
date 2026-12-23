import j6; from j6 import *
from j2 import SET,A1
o=dict(F); F.clear()
x='00af8410'
F[x]=[(l,s.replace('struct V { u32 p; u8 k, l; char y[42]; };','struct V { u32 p; u8 k, l; u16 y; u32 w; };')) for l,s in o[x]]
NN='extern "C" void fn_00aeba40(void*, void*);\nstruct T;\nstruct N { virtual void v0(); virtual void v1(); virtual void v2(T*); virtual void v3(T*); virtual void v4(Rx*); };\nstruct Rx { int z[2]; N* o; int y[4]; u32 n; void** c; %s };\n'
SS=('void set(N* q) { o = q; for (u32 i = 0; i < n; i++) { if (o) o->v4(this); fn_00aeba40(c[i], q); } }','void set(N* q) { o = q; for (u32 i = 0; i < n; i++) { reg(); fn_00aeba40(c[i], q); } } void reg() { if (o) o->v4(this); }')
for ss in SS:
    ad('00aec3b8','._Z1fP1TP2Rx',NN%ss+'extern "C" void fn_00c5fde8(void*, const Op&);\nstruct T { int z[2]; N* o; int y[3]; int l[3]; };\nvoid f(T* t, Rx* r) { fn_00c5fde8(t->l, Op(r)); r->set(t->o); if (t->o) t->o->v3(t); }')
    for j,(it,b) in enumerate((('struct It { Op* p; It(Op* q) : p(q) {} bool operator!=(const It& o) const { return p != o.p; } void operator++() { ++p; } Op& operator*() const { return *p; } }; It bg() { return It(d); } It en() { return It(d + n); }','Ar<Op>::It e = t->a.en(); for (Ar<Op>::It i = t->a.bg(); i != e; ++i) (*i).p->set(0);'),('struct It { Op* p; It(Op* q) : p(q) {} bool operator!=(const It& o) const { return p != o.p; } void operator++() { ++p; } Op& operator*() const { return *p; } }; It bg() { return It(d); } It en() { return It(d + n); }','for (Ar<Op>::It i = t->a.bg(); i != t->a.en(); ++i) (*i).p->set(0);'),('','u32 e = (u32)(t->a.d + t->a.n); for (u32 i = (u32)t->a.d; i != e; i += 4) (*(Op*)i).p->set(0);'),('','int e = (int)(t->a.d + t->a.n); for (int i = (int)t->a.d; i != e; i += 4) (*(Op*)i).p->set(0);'))):
      F.setdefault('00aec1b4',[]).append((str(j),W+PL2+OPD.replace('void clr() {',it+' void clr() {',1)+NN%ss+'struct T { int z[2]; N* o; int y[3]; Ar<Op> a; };\nvoid f(T* t) { '+b+' t->a.clr(); if (t->o) t->o->v2(t); }\n// as ._Z1fP1T 00aec1b4\n'))
SX='struct stub_S { char z[52]; Bf a, b; stub_S(void*); };\nstruct LL { u32 cap, n; int d; };\nextern "C" { void fn_00c796f0(LL*, const stub_S&); int fn_00bc9020(void*); char* fn_00bca9a0(void*); float fn_00bcd260(void*); }\n'
ad('00b25918','._Z1fP1TPv',SX+'struct T { int z[5]; LL l; };\nint f(T* t, void* x) { fn_00c796f0(&t->l, stub_S(x)); return t->l.n - 1; }',SX+'struct T { int z[5]; LL l; int add(void* x) { fn_00c796f0(&l, stub_S(x)); return l.n - 1; } };\nint f(T* t, void* x) { return t->add(x); }')
G='struct E { u8 b[12]; float v[8]; %s };\nstruct G { int z[5]; LL l; };\nstruct G2 { int z[6]; G** d; };\nstruct H { G2* g; int i, j; };\n'
ad('00b25aa8','._Z1fPvS_PP1HS_',*[SX+G%'Bf a; Bf q; int y'.replace('Bf a','int y0[2]; Bf a').replace('; int y','')+'int f(void* s, void*, H** h, void* x) { '+b+' }' for b in ('H* p = *h; G* g = p->g->d[p->i]; fn_00c796f0(&g->l, stub_S(x)); int k = g->l.n - 1; p->j = k; E* e = (E*)g->l.d + k; e->b[2] = fn_00bc9020(s); e->b[7] = 1; return 1;','H* p = *h; G* g = p->g->d[p->i]; fn_00c796f0(&g->l, stub_S(x)); p->j = g->l.n - 1; E* e = &((E*)g->l.d)[p->j]; e->b[2] = fn_00bc9020(s); e->b[7] = 1; return 1;')])
A3=A1.replace('if (q) { fn_00bc87a0(q, s); set(q, m); }','if (!q) return; fn_00bc87a0(q, s); set(q, m);')
for a in (A1,A3):
  PS=PF.replace('struct Bf { u32 n; char* p; Bf()','struct Bf { u32 n; char* p; '+SET%a+'Bf()')
  GG=SX+(G%'int y0[2]; Bf a, q')
  for g in ('H* p = *h; E* e = (E*)p->g->d[p->i]->l.d + p->j;','E& r = ((E*)(*h)->g->d[(*h)->i]->l.d)[(*h)->j]; E* e = &r;'):
    for q,ty in (('','char* s'),):
      ad('00b25550','._Z1fPciPP1H',GG+'int f(char* s, int, H** h) { '+g+' e->a.asg(fn_00bca9a0(s)); e->v[0] = fn_00bcd260(s + 8); e->v[1] = fn_00bcd260(s + 16); e->v[2] = fn_00bcd260(s + 24); e->v[3] = fn_00bcd260(s + 32); return 1; }',p=PS)
      for c in ('if (n <= 3) { e->v[6] = e->v[2]; e->v[7] = e->v[3]; return 1; } e->v[6] = fn_00bcd260(s + 24); e->v[7] = fn_00bcd260(s + 32); if (n > 5) e->b[3] = fn_00bc9020(s + 40); return 1;','if (n > 3) { e->v[6] = fn_00bcd260(s + 24); e->v[7] = fn_00bcd260(s + 32); } else { e->v[6] = e->v[2]; e->v[7] = e->v[3]; } if (n > 5) e->b[3] = fn_00bc9020(s + 40); return 1;'):
        ad('00b24724','._Z1fPciPP1H',GG+'int f(char* s, int n, H** h) { '+g+' e->q.asg(fn_00bca9a0(s)); e->v[4] = fn_00bcd260(s + 8); e->v[5] = fn_00bcd260(s + 16); '+c+' }',p=PS)
ad('00b24ae0','._Z1fP1TRK2OpS3_',*['extern "C" void fn_00c785b4(void*, const struct P&);\nstruct P { Op a, b; P(%s x, %s y) : a(x), b(y) {} };\nstruct T { int z[3]; int l[3]; };\nvoid f(T* t, const Op& a, const Op& b) { %s }'%(ty,ty,b) for ty in ('const Op&','Op') for b in ('Op x(a); Op y(b); fn_00c785b4(t->l, P(x, y));','fn_00c785b4(t->l, P(a, b));')])
XX='struct stub_X { char z[3784]; stub_X(); ~stub_X(); void* operator new(unsigned int n) { return fn_00bc8b30(n); } void operator delete(void* p) { fn_00bc8190(p); } };\nextern "C" { void fn_00bcaa90(stub_X*, char*, long); void fn_00bcdf20(stub_X*, void*, void*); void sV(); }\nstruct B { u32 n; char* p; B(u32 m) : n(m), p(m ? (char*)fn_00b2e4dc(m, 16) : 0) {} ~B() { if (p) fn_00b2e380(p, n); } };\nstruct C { void* t; int a, b; C(void* q) : t(q), a(-1), b(-1) {} };\n'
ad('00b2446c','._Z1fPvPKci',*[XX+'void f(void* t, const char* s, int n) { B b(n + 1); fn_00bc8580(b.p, s, n); b.p[n] = 0; stub_X* x = new stub_X; '+b+' delete x; }' for b in ('C c(t); fn_00bcaa90(x, b.p, n); fn_00bcdf20(x, (void*)sV, &c);','fn_00bcaa90(x, b.p, n); C c(t); fn_00bcdf20(x, (void*)sV, &c);')])
ad('00b2e890','._Z1fjP1Ei',*['struct E { int a, b, c, d; };\nstruct K { int z[15]; };\nextern "C" { extern struct Kt2 { int z; K k[32]; } gk; int fn_00b31d50(K*); u32 fn_00b31d7c(K*, E*, u32, int); }\nu32 f(u32 i, E* o, int mx) { if (i > 31) __asm__ volatile ("tw 31,1,1"); K* k = &gk.k[i]; u32 n = fn_00b31d50(k) + 16; E* b = (E*)fn_00b2e4dc(n * sizeof(E), 16); u32 m = fn_00b31d7c(k, b, n, 0); u32 j; '+l+' fn_00b2e380(b, n * sizeof(E)); return j; }' for l in ('for (j = 0; j < m; j++) { if (j == mx) break; o[j] = b[j]; }','for (j = 0; j < m && j != mx; j++) o[j] = b[j];')])
V4='#include <altivec.h>\ntypedef vector float V;\nstruct M4 { V a, b, c, d; };\nstruct M3 { V a, b, c; };\n'
ad('00b64108','._Z1fPvPP1Q',V4+'struct S { char z[48]; V a, c, b; M4 m; };\nstruct Q { char z[16]; bool k; char y[7]; S** s; };\nstruct T { char z[16]; bool k; char y[47]; %s T(void* p) { fn_00b66e98(this, p); } };\nT* f(void*, Q** q) { Q* s = (*q)->n; return 0; }'%NW) if 0 else None
ad('00c7f628','._Z1fP2ArI1EERKS0_','struct E { Op p; int k; };\nvoid f(Ar<E>* a, const E& e) { a->push(e); }','struct E { Op p; int k; E(const E& o) : p(o.p), k(o.k) {} };\nvoid f(Ar<E>* a, const E& e) { a->push(e); }',p=PL2+OPD)
F['00c7f628']+=[(l+'r',s.replace('p(o.p) { if','p(o.p) { if')) for l,s in []]
Als='''struct Al { u32 n; Al() : n(0) {} };
struct Bs : Al { char* p; Bs(const char* s) : p(dup(*this, s)) {} ~Bs() { %s } static char* dup(Al& a, const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; a.n = m; fn_00bc87a0(q, s); return q; } };
'''
for i,d in enumerate(('if (p && n) fn_00b2e380(p, n);','')):
  for j,(l,c) in enumerate((('struct L1 : stub_D, Bs { L1(const char* s) : Bs(s) {} virtual ~L1() {} };','b(s)'),('struct L1 : stub_D { Bs b; L1(const char* s) : b(s) {} virtual ~L1() {} };',''))):
    ad('00b256b8','._Z1fP1TPKch',Als%d+l+'\nstruct K : L1 { u8 k; Ar<Op> a; K(const char* s, u8 x) : L1(s), k(x) {} virtual ~K(); };\nstruct LL { u32 cap, n; void* d; };\nextern "C" void fn_00c78418(LL*, const Op&);\nstruct T { int z[4]; LL l; };\nint f(T* t, const char* s, u8 x) { fn_00c78418(&t->l, Op((Rx*)new K(s, x))); return t->l.n - 1; }')
if __name__=='__main__': main()
