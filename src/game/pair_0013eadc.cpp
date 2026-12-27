#include "wkc2.h"
struct K { char p[72]; int x; }; struct M { char p[21216]; K k; }; struct P { char p[856012]; M* m; K* k() { return m ? &m->k : 0; } }; static inline int* X_(K* k) { return k ? &k->x : 0; } struct S { int z[5]; u32 a; int y; u32 b; }; struct G { char p[128]; P* m; };
extern G* g_014a54b8; extern "C" void fn_00142708(void*, u32, u32); 
extern "C" void fn_0013eadc(S* s) { K* k = g_014a54b8->m->k(); fn_00142708(k ? &k->x : 0, s->a, s->b + 1); }
