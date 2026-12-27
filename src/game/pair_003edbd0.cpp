#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { struct Q { char p[76]; void* t; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; struct T { char p[58]; s16 b58, b60; }; T* fn_004683e8(void*, void*, int); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void* id(); virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15(); virtual void w16(); virtual void w17(); virtual void w18(); virtual s16 hp(); char p[36]; s16 h40, h42; };
extern "C" s16 fn_003edbd0(S* s, int k) { float f = s->h42; if (k) { T* t = fn_004683e8(g_014a54b8->r->q->t, s->id(), 1); if (t) f += t->b60; } if (s->hp() <= 0) f *= 0.5f; return (s16)f; }
