extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
struct ND_00ca7ea8 { ND_00ca7ea8* nx; };
struct FL_00ca7ea8 { ND_00ca7ea8* h; int n; ND_00ca7ea8* get() { ND_00ca7ea8* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00ca7ea8* p) { n++; p->nx = h; h = p; } };
extern "C" { void fn_00c8f930(struct MM_00ca7ea8*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c97520(void*); void fn_00c922e8(void*); void fn_00cd8650(void*); void fn_00cb6928(void*); }
struct MM_00ca7ea8 { char z[36]; int lim; FL_00ca7ea8 f[17]; void rel(ND_00ca7ea8* p, int k, int s) { if (f[k].n < lim) { FL_00ca7ea8* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct MT_00ca7ea8 { MM_00ca7ea8* f_0; };
extern __thread MT_00ca7ea8 tls_00bdd1b0_0;
struct B0_00ca7ea8 { virtual ~B0_00ca7ea8() {} };
struct RO_00ca7ea8 : B0_00ca7ea8 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00ca7ea8*)p)->size, 27); } };
struct X_00ca7ea8 : RO_00ca7ea8 { virtual ~X_00ca7ea8() {} };
struct Y_00ca7ea8 : X_00ca7ea8 { virtual ~Y_00ca7ea8() {} };
template <class T_00ca7ea8> struct Hk_00ca7ea8 { T_00ca7ea8* d; int n; int cap; T_00ca7ea8& operator[](int i) { return d[i]; } void cd() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca7ea8), 24); d = 0; n = 0; cap = (cap & 0x40000000) | 0x80000000; } ~Hk_00ca7ea8() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca7ea8), 24); } };
struct Q_00ca7ea8 { int sz; int cur; Hk_00ca7ea8<void*> a; void clr() { Hk_00ca7ea8<void*>& a = this->a; for (int i = 0; i < a.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, a[i], sz, 1); a.cd(); cur = sz; } ~Q_00ca7ea8() { clr(); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND_00ca7ea8*)p, 2, 22); } };
struct T_00ca7ea8 : X_00ca7ea8 { Q_00ca7ea8* q; int x; virtual ~T_00ca7ea8(); };
T_00ca7ea8::~T_00ca7ea8() { if (!x) delete q; }
// as ._ZN10T_00ca7ea8D1Ev 00ca7ea8
