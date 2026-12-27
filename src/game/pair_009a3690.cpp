#include "wkc2.h"
struct H; void* operator new(__SIZE_TYPE__, H*) throw() __asm__("fn_009aa764"); void operator delete(void*, H*) throw() __asm__("fn_00bcd3b0");
struct D; struct M { char z[68]; H* h; char z1[4]; u8 err; }; struct Li; struct G { char z[12]; M* m; char z1[8]; Li* l; };
extern "C" { extern G g_0152ddd8; extern char g_01365638[]; extern char g_01365518[]; void fn_009aa4b8(void*, int); void fn_009aa4c8(void*); int fn_009aa5c4(void*, int); char* fn_00bca9a0(void*); extern char g_011aff30[]; u32 fn_00bc86f0(void*, const char*, int, int, int, int); void fn_009aaa08(Li*, D*); struct FD { void* f; int t; }; }
extern "C" { static void __attribute__((noinline)) stub_0099d7d0(M* a0, int a1, int a2) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2)); } }
struct BB { void* vt; BB() { vt = g_01365638; fn_009aa4b8(this, 0); } ~BB() { vt = g_01365638; fn_009aa4c8(this); } };
struct D : BB { char z[8]; u32 t; bool b;  D(int k) { vt = g_01365518; fn_009aa5c4(this, k); } void go(int k) { ((void (*)(D*, int))((FD**)vt)[2])(this, k); } };
extern "C" { static u8 __attribute__((noinline)) stub_009a0a64(M* a0, const char* a1) { u8 r; return r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1));} }
struct SV { SV() {} int t, v; };
extern "C" int fn_009a3690(SV* s) { H* h = g_0152ddd8.m->h; if (!g_0152ddd8.l) return 0; D* d = new(h) D(4); if (!d) { g_0152ddd8.m->err = 8; return 0; } stub_0099d7d0(g_0152ddd8.m, 36, 0); const char* n0 = fn_00bca9a0(s); u32 t = fn_00bc86f0(g_011aff30, n0, 0, -1, 0, 0); const char* n = fn_00bca9a0(s + 1); u8 k = stub_009a0a64(g_0152ddd8.m, n); d->go(4); d->b = (float)k != 0.0f; d->t = t; fn_009aaa08(g_0152ddd8.l, d); return 1;}
