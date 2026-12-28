#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct X { u32 z; void* v; }; struct F { u32 v; void off(u32 m) { v &= ~m; } void on(u32 m) { v |= m; } bool is(u32 m) const { return (v & m) != 0; } }; struct M { char p[15180]; s16 h15180, h15182; }; struct P40 { char p[264868]; bool b; }; struct RR { char p[310]; s16 h310; }; struct S { char f0[36]; M* m; P40* p40; char f1[156]; u32 id; char f2[109954]; s16 h158, h160; bool b162; char f3[9]; F f; int st; char f4[6720]; u32 k900; u16 h904, h906; }; struct GT { char p[12]; float f12; }; extern "C" { extern GT g_0150abc8; u8 fn_006af06c(M*, int); void fn_006ad43c(M*, u32); int fn_006b056c(M*, u32, u16, u16); void fn_006ab868(M*); void fn_0004fbe4(D*, u32, u32, float, float, int); void fn_006b0ec8(M*, int, void*, int); void fn_0004dfc8(D*, u32, u32, int, int); void fn_0004fe94(D*, u32, u32, float); void fn_006bdb10(M*, int, void*); void fn_006ca41c(M*, char*, s16, int, int, int, int, int); void fn_006b0328(M*, char*, char*, char*); u8 fn_0004ff0c(D*, u32, u32); }
extern "C" static RR* __attribute__((noinline)) stub_007b3238(S* p0) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_007b5d2c(S* s, void*, D1* d, X* x) { u32 w = d->w;
if (s->f.v & 0x400) { if (!fn_006af06c(s->m, 11)) return 4; s->f.off(0x400); fn_006ad43c(s->m, s->k900); fn_006b056c(s->m, s->k900, s->h904, s->h906); fn_006ab868(s->m); return 1; }
if (s->f.v & 2) { s->f.off(2); fn_0004dfc8(d, w, s->id, 1, 0); fn_0004fe94(d, w, s->id, 0.0f); s->b162 = 1; fn_006bdb10(s->m, 47, x->v); return 1; }
if (s->f.v & 1) { s->f.off(1); fn_006b0ec8(s->m, 45, x->v, 3); { M* m = s->m; s16 a_ = s->h158, b_ = s->h160; m->h15180 = a_; m->h15182 = b_; } s->p40->b = 1; return 1; }
if (s->f.v & 16) { s->f.off(16); RR* r = stub_007b3238(s); fn_006ca41c(s->m, r->p, r->h310, 0, 0, 0, 0, 0); fn_006b0328(s->m, r->p + 64, r->p + 192, r->p + 241); return 1; }
if (s->st == 1) { fn_0004fbe4(d, w, 2319, 0.0f, g_0150abc8.f12, 4); s->st = 2; return 4; }
if (s->st == 2) { if (!fn_0004ff0c(d, w, 2319)) s->st = 3; return 4; }
if (s->st == 3) { s->st = 1; return 5; }
return 4; }
