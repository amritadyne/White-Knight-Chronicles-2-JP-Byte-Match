#include "wkc2.h"
struct H; void* operator new(__SIZE_TYPE__, H*) throw() __asm__("fn_009aa764"); void operator delete(void*, H*) throw() __asm__("fn_00bcd3b0");
struct D; struct M { char z[68]; H* h; char z1[4]; u8 err; }; struct Li; struct G { char z[12]; M* m; char z1[8]; Li* l; };
extern "C" { extern G g_0152ddd8; extern char g_01365638[]; extern char g_013655a8[]; void fn_009aa4b8(void*, int); void fn_009aa4c8(void*); void fn_009aa524(void*, int); float fn_00bcd260(void*); void fn_009aaa08(Li*, D*); struct FD { void* f; void* t; }; }
extern "C" { static void __attribute__((noinline)) stub_0099d7d0(M* a0, int a1, int a2) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2)); } }
struct BB { void* vt; BB() { vt = g_01365638; fn_009aa4b8(this, 0); } ~BB() { vt = g_01365638; fn_009aa4c8(this); } };
struct D : BB { char z[8]; float t; int z2; u8 b; char z1[3]; D(int k) { vt = g_013655a8; fn_009aa524(this, k); } void go(int k) { ((void (*)(D*, int))((FD**)vt)[2])(this, k); } };
extern "C" int fn_009a3a44(void* s) { H* h = g_0152ddd8.m->h; if (!g_0152ddd8.l) return 0; D* d = new(h) D(2); if (!d) { g_0152ddd8.m->err = 8; return 0; } stub_0099d7d0(g_0152ddd8.m, 40, 0); float t = fn_00bcd260(s); d->go(2); d->t = t; d->b = 1; fn_009aaa08(g_0152ddd8.l, d); return 1; }
