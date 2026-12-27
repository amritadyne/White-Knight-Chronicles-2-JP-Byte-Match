extern "C" void stub_any();
#include "wkc2.h"
struct ND_00caa438 { ND_00caa438* nx; };
struct FL_00caa438 { ND_00caa438* h; int n; ND_00caa438* get() { ND_00caa438* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00caa438* p) { n++; p->nx = h; h = p; } };
extern "C" { void fn_00c8f930(struct MM_00caa438*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c97520(void*); void fn_00c922e8(void*); void fn_00cd8650(void*); void fn_00cb6928(void*); }
struct MM_00caa438 { char z[36]; int lim; FL_00caa438 f[17]; void rel(ND_00caa438* p, int k, int s) { if (f[k].n < lim) { FL_00caa438* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct MT_00caa438 { MM_00caa438* f_0; };
extern __thread MT_00caa438 tls_00bdd1b0_0;
struct B0_00caa438 { virtual ~B0_00caa438() {} };
struct RO_00caa438 : B0_00caa438 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00caa438*)p)->size, 22); } };
struct X_00caa438 : RO_00caa438 { virtual ~X_00caa438() {} };
struct Y_00caa438 : X_00caa438 { virtual ~Y_00caa438() {} };
struct X1_00caa438 { int z; ~X1_00caa438() { fn_00cb6928(this); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND_00caa438*)p, 1, 1); } };
struct Y1_00caa438 { int z; ~Y1_00caa438() { fn_00cd8650(this); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND_00caa438*)p, 4, 22); } };
struct T_00caa438 : X_00caa438 { void* p; int n, m; u8 u; int w; X1_00caa438* x; int y; Y1_00caa438* q[4]; virtual ~T_00caa438(); };
T_00caa438::~T_00caa438() { fn_00c97520(p); fn_00c922e8(p); for (int i = 0; i < n; i++) delete q[i]; delete x; }
// as ._ZN10T_00caa438D0Ev 00caa438
