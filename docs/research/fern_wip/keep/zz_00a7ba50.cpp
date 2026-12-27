#include "wkc2.h"
struct Gt { u32 z[13]; char** v; int n; }; typedef Gt Gs;
extern "C" int fn_00bc97a0(const char*, const char*);
extern Gs g_01534ab0_; 
int f(const char* s) { Gs* g = &g_01534ab0_; int n = g->n; char** v = g->v; for (int i = 0; i < n; i++) if (fn_00bc97a0(v[i], s) == 0) return i; return -1; }
// as ._Z1fPKc 00a7ba50
