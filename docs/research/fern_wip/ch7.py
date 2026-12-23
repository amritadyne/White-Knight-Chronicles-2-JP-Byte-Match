import chain; from chain import *
P='''extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C { stub_C(); virtual ~stub_C(); };
struct Rx { int z[4]; int a, b; };
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T** d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt { char c[K]; };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} Pn(u32 m) : p(0), n(0) { if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } ~Pn() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } T& operator[](int i) { return p[i]; } };
'''
C.clear()
def ad(xs,sym,*b):
    for x in xs.split(): C.setdefault(x,[]).extend(('%d'%(i+len(C.get(x,[]))),W+P+t+'\n// as %s %s\n'%(sym,x)) for i,t in enumerate(b))
b='struct L1 : stub_C { int z; Op h; L1(Rx* p) : h(p) {} virtual ~L1() {} };\nstruct T : L1 { T(Rx* p); virtual ~T(); };\n'
ad('00b51b40 00b51bfc 00b51dc8 00b51e84','._ZN1TC1EP2Rx',b+'T::T(Rx* p) : L1(p) {}',(b+'T::T(Rx* p) : L1(p) {}').replace('struct L1 :','struct L0 : stub_C { virtual ~L0() {} };\nstruct L1 :').replace('L1 : stub_C','L1 : L0'))
f=(b+'T* mk(Rx* p) { return new T(p); }').replace('T(Rx* p); virtual ~T();','T(Rx* p) : L1(p) {} virtual ~T(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); }')
ad('00b51980 00b51a60','._Z2mkP2Rx',f,f.replace('struct L1 :','struct L0 : stub_C { virtual ~L0() {} };\nstruct L1 :').replace('L1 : stub_C','L1 : L0'))
f=f.replace('mk(','mk(int, ')
ad('00b51980 00b51a60','._Z2mkiP2Rx',f,f.replace('struct L1 :','struct L0 : stub_C { virtual ~L0() {} };\nstruct L1 :').replace('L1 : stub_C','L1 : L0'))
L='struct L1 : stub_C { virtual ~L1() {} };\n'
ad('00b25324 00b253e4','._ZN1TC1ERK2Op',L+'struct T : L1 { int z; Op h; Ar<void> a; T(const Op& o); virtual ~T(); };\nT::T(const Op& o) : h(o) {}')
ad('00b6d0b4 00b6d6ac','._ZN1TC1EP2Rx',L+'struct T : L1 { int z; Op h; int y; float a, b; T(Rx* o); virtual ~T(); };\nT::T(Rx* o) : h(o) { a = (float)o->a; b = (float)o->b; }',L+'struct T : L1 { int z; Op h; int y; float a, b; T(Rx* o); virtual ~T(); };\nT::T(Rx* o) : h(o), a((float)h.p->a), b((float)h.p->b) {}',L+'struct T : L1 { int z; Op h; int y; float a, b; T(Rx* o); virtual ~T(); };\nT::T(Rx* o) : h(o) { b = (float)o->b; a = (float)o->a; }')
ad('00b263d8 00b264e8','._ZN1TC1ERK2OpRK2Of',L+'struct T : L1 { int z; Of f; Op h; T(const Op& o, const Of& g); virtual ~T(); };\nT::T(const Op& o, const Of& g) : f(g), h(o) {}')
for x,g in (('00b6eca4','0b3f0'),('00b6ee28','0b3f0'),('00b6efac','0af38'),('00b6f130','0af38'),('00b6f2b4','0b2a4'),('00b6f438','0b2a4')):
    H='struct Nd { char z[8]; char nm[4]; };\nstruct Tb { int z[7]; int n; Nd** v; };\nstruct Sr { int z[2]; Tb* t; };\nstruct Y;\nextern "C" int fn_00b%s(Y*, char*);\nstruct T : stub_C { int z; Pn<int> a; T(Sr* s, Y* y); virtual ~T(); };\n'%g
    ad(x,'._ZN1TC1EP2SrP1Y',H+'T::T(Sr* s, Y* y) : a(s->t->n) { int n = s->t->n; for (int i = 0; i < n; i++) { int k = fn_00b%s(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } }'%g,
     H+'T::T(Sr* s, Y* y) { int n = s->t->n; if (n) { a.p = (int*)fn_00b2e4dc(n * 4, 16); a.n = n; for (int i = 0; i != n; i++) { int k = fn_00b%s(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } } }'%g,
     H+'T::T(Sr* s, Y* y) { int n = s->t->n; if (n) { a.p = (int*)fn_00b2e4dc(n * 4, 16); a.n = n; } for (int i = 0; i != n; i++) { int k = fn_00b%s(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } }'%g)
b='struct Q { int a; Op p; Q(const Q& o) : a(o.a), p(o.p) {} };\nstruct L1 : stub_C { int z; Q h; L1(Q q) : h(q) {} virtual ~L1() {} };\nstruct T : L1 { T(const Q& p); virtual ~T(); };\nT::T(const Q& p) : L1(p) {}'
ad('00b51800 00b51cb8','._ZN1TC1ERK1Q',b)
b='struct S8 { u16 a, b, c, d; };\nstruct L1 : stub_C { int z; int w; Op h; L1(Rx* p, int v) : w(v), h(p) {} virtual ~L1() {} };\nstruct T : L1 { Pn<S8> a; T(Rx* p, int, int v, const S8* s, int n); virtual ~T(); };\n'
ad('00b55028 00b5159c','._ZN1TC1EP2RxiiPK2S8i',b+'T::T(Rx* p, int, int v, const S8* s, int n) : L1(p, v), a(n) { for (u32 i = 0; i < (u32)n; i++) a[i] = s[i]; }',b+'T::T(Rx* p, int, int v, const S8* s, int n) : L1(p, v), a(n) { for (int i = 0; i != n; i++) a[i] = s[i]; }')
if __name__=='__main__': run({k:v for k,v in C.items() if len(sys.argv)<2 or k in sys.argv[1:]},45)
