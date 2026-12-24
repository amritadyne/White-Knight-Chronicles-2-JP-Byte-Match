extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b042d8 { u32 k, len, x, y; inline Nd_00b042d8() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b042d8 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b042d8* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b042d8*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b042d8 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b042d8 { u32 a, b, c, d; }; struct Df_00b042d8 { float a, b, c, d; }; struct Dx_00b042d8 { float a; u32 b; };
struct C_00b042d8 { Bf_00b042d8* b; u32 h; Nd_00b042d8* n; inline void grow() { Nd_00b042d8* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b042d8; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b042d8*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
struct Te_00b042d8 { u32 a, b, c; char d, e; u8 f, g; u32 h, w, i, j; };
struct Tx_00b042d8 { u32 z[4]; void* t; };
extern "C" Te_00b042d8* fn_00b84da8(void*);
void f_00b042d8(C_00b042d8* c, u32 a, Tx_00b042d8* t) { if (c->b->cap - c->b->cur <= 160) c->grow(); Pk_00b042d8* p = (Pk_00b042d8*)fn_00c62684(c, 32); Te_00b042d8* o = fn_00b84da8(t->t); Te_00b042d8* d = (Te_00b042d8*)fn_00b32654(c->b, 32); *d = *o; u32 w = o->w; if (o->f == 1) w |= 0x80000000; p->t = 13; p->u.s.e = (u32)d; p->u.s.g = w; p->u.s.c = 32; p->u.s.d = 0; *(u32*)(p + 1) = a; p->n = 16; Bf_00b042d8* q = c->b; q->set = false; q->cur = q->last + 32; }
// as ._Z10f_00b042d8P10C_00b042d8jP11Tx_00b042d8 00b042d8
