#include "wkc2.h"
struct V { int t, v; }; struct P; struct B { char p_[264]; P* p; }; struct A { char p[8]; B* b; }; struct G { char p[108]; A* a; }; extern G* g;
extern "C" { u32 fn_0003f9e4(V*); const char* fn_0003faac(V*); void fn_0003facc(V*, float); float fn_003d7fd4(P*, u32); float fn_003dd050(P*, const char*); }
static inline P* get() { if (!g->a) return 0; if (!g->a->b) return 0; return g->a->b->p; }
extern "C" int fn_003396dc(V* v, int n) { float r; if (n != 2) return 0; P* p = get(); if (!p) return 0; if (v->t == 2) r = fn_003dd050(p, fn_0003faac(v++)); else r = fn_003d7fd4(p, fn_0003f9e4(v++)); fn_0003facc(v, r); return 1; }
