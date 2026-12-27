#include "wkc2.h"
extern "C" { int fn_001242c0(void*, int, int, int); struct P { char p[116]; u8 on; }; P* fn_003f4c58(u32); bool fn_0054bb74(); struct M { char p[23228]; char q[4]; }; struct W1 { char p[21216]; char q[2012]; u32 fl; }; struct T { char p[284]; u32 h; }; struct R { int a, b; T* t; }; struct W { char p[851968 + 4044]; W1* w; }; struct G { char p[108]; R* r; char q[16]; W* w; }; extern G* g_00344b70_0;
struct Q { char p[2012]; u32 fl; }; static inline Q* gq(G* g) { return g->w->w ? (Q*)((char*)g->w->w + 21216) : 0; }
extern "C" int fn_00344b70() { if (!fn_0054bb74()) return 1; fn_003f4c58(g_00344b70_0->r->t->h)->on = false; Q* q = gq(g_00344b70_0); if (q && (q->fl & 4)) fn_001242c0(g_00344b70_0->w->w, 0, 0, 0); return 1; } }
