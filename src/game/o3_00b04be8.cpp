extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b04be8 { u32 k, len, x, y; inline Nd_00b04be8() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b04be8 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b04be8* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b04be8*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b04be8 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b04be8 { u32 a, b, c, d; }; struct Df_00b04be8 { float a, b, c, d; }; struct Dx_00b04be8 { float a; u32 b; };
struct C_00b04be8 { Bf_00b04be8* b; u32 h; Nd_00b04be8* n; inline void grow() { Nd_00b04be8* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b04be8; b->nw(); } };
void* f_00b04be8(C_00b04be8* c, u32 n, u32 m) { if (c->b->cap - c->b->cur <= m + 128) c->grow(); if (!c->b->fit(n)) c->grow(); return c->b->get(n); }
// as ._Z10f_00b04be8P10C_00b04be8jj 00b04be8
