extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
struct ND { ND* nx; };
struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } };
extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c97520(void*); void fn_00c922e8(void*); void fn_00cd8650(void*); void fn_00cb6928(void*); }
struct MM { char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct MT { MM* f_0; };
extern __thread MT tls_00bdd1b0_0;
struct B0 { virtual ~B0() {} };
struct RO : B0 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 27); } };
struct X : RO { virtual ~X() {} };
struct Y : X { virtual ~Y() {} };
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } void cd() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); d = 0; n = 0; cap = (cap & 0x40000000) | 0x80000000; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct Q { int sz; int cur; Hk<void*> a; void clr() { Hk<void*>& a = this->a; for (int i = 0; i < a.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, a[i], sz, 1); a.cd(); cur = sz; } ~Q() { clr(); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND*)p, 2, 22); } };
struct T : X { Q* q; int x; virtual ~T(); };
T::~T() { if (!x) delete q; }
// as ._ZN1TD1Ev 00ca7ea8
