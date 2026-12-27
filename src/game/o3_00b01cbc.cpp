extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b01cbc { u32 k, len, x, y; inline Nd_00b01cbc() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b01cbc { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; int z8[12]; void* x76; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b01cbc* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b01cbc*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b01cbc { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b01cbc { u32 a, b, c, d; }; struct Df_00b01cbc { float a, b, c, d; }; struct Dx_00b01cbc { float a; u32 b; };
struct C_00b01cbc { Bf_00b01cbc* b; u32 h; Nd_00b01cbc* n; inline void ini() { h = b->h; } inline void st() { n = new (fn_00b3258c(b, 16)) Nd_00b01cbc; b->nw(); } inline void grow() { Nd_00b01cbc* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b01cbc; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b01cbc*, u32); void* fn_00c62684(void*, u32); static __attribute__((noinline)) void stub_fn_00b00ec4(u32 a, void* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00b3d670(void*); }
extern void* g2 __asm__("lbl_G2");
void f_00b01cbc(C_00b01cbc* c) { fn_00b3d670(g); c->b = fn_00b3d44c(g, 1); c->h = c->b->h; Bf_00b01cbc* q = c->b; q->x76 = fn_00b32654(q, 528); stub_fn_00b00ec4((u32)c->b->x76, g2); c->st(); }
// as ._Z10f_00b01cbcP10C_00b01cbc 00b01cbc
