// Pool with parallel arrays: frees every array through the engine's block handles.
#include "wkc2.h"
struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };
extern "C" void fn_0002b8ec(K, void*, u32);
struct Rec { char c[112]; };
struct Pb { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; void fp(void*& p, u32 z) { fn_0002b8ec(K(tag), p, cnt * z); } void go0() { if (r) { fn_0002b8ec(K(tag), r, (cnt * 112) & ~15); r = 0; } ff = 0; cnt = 0; tag = -1; w = 0; } };
struct P : Pb { void *a, *b, *c, *d, *e, *g;  void ar() { if (a) fn_0002b8ec(K(tag), a, cnt * 16); if (b) fp(b, 16); if (c) fp(c, 16); if (d) fp(d, 16); if (e) fp(e, 4); if (g) fp(g, 1); a = 0; b = 0; c = 0; d = 0; e = 0; g = 0; } void go() { ar(); go0(); } };
extern "C" void fn_00bddfa8(P* p) { p->go(); }
