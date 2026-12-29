#include "wkc2.h"
#include "wkc2_ref.h"
typedef Ref<2> R20; typedef Ref<1> R12;
extern "C" { void* fn_00bc2ee0(void*, const void*, unsigned int); }
extern "C" { void* fn_00c1b140(void*); void fn_00c1b0a8(void*, void*); void* fn_00c1b200(void*); void fn_00c1b010(void*, void*); }
struct Al { char a[16]; char f[4656]; char h[4656]; void* get() { return fn_00c1b140(f); } void put(void* p) { fn_00c1b0a8(f, p); } void* get2() { return fn_00c1b200(h); } void put2(void* p) { fn_00c1b010(h, p); } }; Al g_014ef410;
struct NN {}; inline void* operator new(__SIZE_TYPE__ n, void* p, NN) throw() { return p; }
struct N { u32 k; R20 a; R12 b, c; N* nx; void set(u32 x, R20& o) { k = x; a = o; } void sa(R20& o) { a = o; } void sc(R12& q, R12& p) { c = q; b = p; } void s1(R12& q) { c = q; } void s2(R12& p) { b = p; } }; struct L { N* h; };
extern "C" void fn_002d392c(L* l, u32 k, R20& o, R12& p, R12& q) { N* n = new (g_014ef410.get2(), NN()) N; n->k = k; n->a = o; n->c = q; n->b = p; n->nx = l->h; l->h = n; }
