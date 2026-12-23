from fam import *; import fam
PL2='extern "C" void fn_00bcc290(void*, void*);\ninline void* operator new(unsigned int, void* p) throw() { return p; }\ninline void operator delete(void* a, void* b) { fn_00bcc290(a, b); }\n'
OPD=PF.replace('T& operator[](int i) { return d[i]; } };\ntemplate <class T> struct Pn',AVG+AVP+'''void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); n = 0; d = 0; cap = 0; } } Ar& operator=(const Ar& o); T& operator[](int i) { return d[i]; } };
template <class T> struct Pn''',1)
OE='template <class T> Ar<T>& Ar<T>::operator=(const Ar<T>& o) { %s return *this; }\n'
IN='T* q = (T*)fn_00b2e4dc(o.cap * sizeof(T), 16); if (q) { for (u32 i = 0; i < o.n; i++) new (&q[i]) T(o.d[i]); clr(); %s }'
i0=['if (o.cap == 0) { clr(); } else { '+IN%'d = q; n = o.n; cap = o.cap;'+' }','if (o.cap == 0) clr(); else { '+IN%'n = o.n; cap = o.cap; d = q;'+' }','if (o.cap) { '+IN%'cap = o.cap; n = o.n; d = q;'+' } else clr();','if (o.cap == 0) { clr(); return *this; } '+IN%'n = o.n; cap = o.cap; d = q;']
for x in ('00c60648','00c60bf8'): ad(x,'._ZN2ArI2OpEaSERKS1_',*[OE%b+'template struct Ar<Op>;' for b in i0],p=PL2+OPD)
E='''template <> Ar<Kt<16> >::Ar(const Ar<Kt<16> >& o);
'''
EP='''struct K16 { int v[4]; };
extern "C" { void fn_00c60398(Ar<K16>*, const Ar<K16>&); void fn_00c60648(Ar<Op>*, const Ar<Op>&); }
struct A1 : Ar<K16> { A1(const A1& o) { fn_00c60398(this, o); } };
struct A2 : Ar<Op> { A2(const A2& o) { fn_00c60648(this, o); } };
struct M1 { A1 a; int k; };
struct E { %s b; M1 m; A2 c; K16 v; };
void f(Ar<E>* t, const E& e) { t->push(e); }'''
for x in ('00c608f0','00c627cc'): ad(x,'._Z1fP2ArI1EERKS0_',EP%'u8',EP%'bool',p=PL2+OPD)
D='struct L0 { virtual ~L0() {} };\nstruct S { Op a[4]; Op b; int z[10]; };\nstruct T : L0 { int z; Op a, b; Op c[4]; Op e; int y; S s[16]; virtual ~T(); };\nT::~T() {}'
D2=D.replace('struct S { Op a[4]; Op b; int z[10]; };','struct S4 { Op a[4]; };\nstruct S { S4 a; Op b; int z[10]; };').replace('Op c[4]; Op e;','S4 c; Op e;')
ad('00c79eb8','._ZN1TD1Ev',D,D2)
ad('00c7a248','._ZN1TD0Ev',D,D2)
if __name__=='__main__': main()
