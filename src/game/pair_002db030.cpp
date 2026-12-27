#include "wkc2.h"
extern "C" { struct pa { u32 f_0; }; struct pb { pa* f_0; }; struct A { pb* f_0; u32 f_4; };
extern "C" u32 fn_002db030(A* a0, int a1, int a2) { u32 b = a0->f_4 + a0->f_0->f_0->f_0; u32* h = (u32*)(b + ((u32*)b)[4]); int x = a1 * h[4] + ((u32*)b)[5]; u32 y = b + a2 * h[3]; u32 p = ((u32*)(x + b))[1]; y += p; return b + *(u32*)y; } }
