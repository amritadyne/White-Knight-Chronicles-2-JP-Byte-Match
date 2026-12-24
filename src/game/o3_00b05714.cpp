extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b05714 { u32 k, len, x, y; inline Nd_00b05714() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b05714 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b05714* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b05714*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b05714 { u16 t, n; union { u32 a; int e; short s[2]; }; u32 b, c; u32 d; };
struct C_00b05714 { Bf_00b05714* b; u32 h; Nd_00b05714* n; inline void grow() { Nd_00b05714* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b05714; b->nw(); } };
void f_00b05714(C_00b05714* c, u32 v) { if (!c->b->fit(32)) c->grow(); Bf_00b05714* q = c->b; q->last = q->cur; char* z = q->base; z += q->last; Pk_00b05714* p = (Pk_00b05714*)z; p->a = 0; p->t = 34; p->n = 16; p->d = v; q->set = false; q->cur = q->last + 32; }
// as ._Z10f_00b05714P10C_00b05714j 00b05714
