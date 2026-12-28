// flags: -O2
#include "wkc2.h"
struct K { char* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };
struct Rec { char c[112]; };
extern "C" void* fn_0002b9a0(K, u32, int);
static inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n & ~15, 0); }
static inline void* Al2(int t, const u32 n) { return fn_0002b9a0(K(t), n & ~15, 0); }
struct Cfg { int tag; u32 z; void* w; u16 n; bool ext; };
struct P { u32 v; void* ff; void* cnt; int tag; Rec* a; u16* w; int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0); if (!a) return 0; } tag = c->tag; ff = 0; cnt = c->n; w = c->w; return 1; } };
extern "C" int fn_00bdd8e8(P* p, const Cfg* c) { return p->init(c); }
