extern "C" void stub_any();
#include "wkc2.h"
struct ND { ND* nx; };
struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } };
extern "C" { void fn_00c8f930(struct MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c97520(void*); void fn_00c922e8(void*); void fn_00cd8650(void*); void fn_00cb6928(void*); }
struct MM { char z[36]; int lim; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct MT { MM* f_0; };
extern __thread MT tls_00bdd1b0_0;
struct B0 { virtual ~B0() {} };
struct RO : B0 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 22); } };
struct X : RO { virtual ~X() {} };
struct Y : X { virtual ~Y() {} };
struct X1 { int z; ~X1() { fn_00cb6928(this); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND*)p, 1, 1); } };
struct Y1 { int z; ~Y1() { fn_00cd8650(this); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND*)p, 4, 22); } };
struct T : X { void* p; int n, m; u8 u; int w; X1* x; int y; Y1* q[4]; virtual ~T(); };
T::~T() { fn_00c97520(p); fn_00c922e8(p); for (int i = 0; i < n; i++) delete q[i]; delete x; }
// as ._ZN1TD0Ev 00caa438
