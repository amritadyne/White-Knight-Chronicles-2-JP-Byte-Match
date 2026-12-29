#include "wkc2.h"
struct V { s8 a, b, c, d; }; struct P { char p[18]; V k18, k22; }; struct O { char p[292]; float k292, k296, k300, k304, k308, k312, k316, k320; u32 k324; };
extern "C" static bool __attribute__((noinline)) stub_005a5198(struct S* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" struct H1* fn_00559768(S*);
extern "C" static P* __attribute__((noinline)) stub_005a5bc4(struct W* p0, H1* p1) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" bool fn_005a5c7c(S* s, O* o, W* w) { if (!stub_005a5198(s)) return false; P* p = stub_005a5bc4(w, fn_00559768(s)); if (p) { V* v = &p->k18; o->k292 = v->a; o->k296 = v->c; o->k300 = v->b; o->k304 = v->d; V* u = &p->k22; o->k308 = u->a; o->k312 = u->d; o->k316 = u->c; o->k320 = u->b; o->k324 = 0; } return true; }
