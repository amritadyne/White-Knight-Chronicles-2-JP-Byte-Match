extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b05b00 { u32 k, len, x, y; inline Nd_00b05b00() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b05b00 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b05b00* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b05b00*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b05b00 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b05b00 { u32 a, b, c, d; }; struct Df_00b05b00 { float a, b, c, d; }; struct Dx_00b05b00 { float a; u32 b; };
struct C_00b05b00 { Bf_00b05b00* b; u32 h; Nd_00b05b00* n; inline void grow() { Nd_00b05b00* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b05b00; b->nw(); } };
struct Dv_00b05b00 { u16 x, y, w, h; float n, f; float s[4]; float o[4]; };
struct F4_00b05b00 { float v[4]; };
void f_00b05b00(C_00b05b00* c, u32 x, u32 y, u32 w, u32 h, float n1, float f1, const F4_00b05b00* a, const F4_00b05b00* b) { if (!c->b->fit(64)) c->grow(); Pk_00b05b00* p = (Pk_00b05b00*)c->b->get(64); p->t = 31; p->n = 48; p->u.i.v = 0; Dv_00b05b00* d = (Dv_00b05b00*)(p + 1); d->x = x; d->y = y; d->w = w; d->h = h; d->n = n1; d->f = f1; if (a && b) { for (int i = 0; i < 4; i++) { d->s[i] = a->v[i]; d->o[i] = b->v[i]; } } else { d->s[0] = d->w * 0.5f; d->s[1] = d->h * -0.5f; d->s[2] = (d->f - d->n) * 0.5f; d->s[3] = 0; d->o[0] = d->x + d->s[0]; d->o[1] = ((float)d->h - d->y) + d->s[1]; d->o[2] = (d->f + d->n) * 0.5f; d->o[3] = 0; } Bf_00b05b00* q = c->b; q->set = false; q->cur = q->last + 64; }
// as ._Z10f_00b05b00P10C_00b05b00jjjjffPK11F4_00b05b00S3_ 00b05b00
