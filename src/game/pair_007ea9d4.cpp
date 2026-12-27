#include "wkc2.h"
struct P { char p[992]; u16 n; char q[986]; u32 a : 1, b : 1, c : 30; }; struct S { char p0[4320]; P* p; }; extern "C" void fn_001cf5a0(void*, u16); 
extern "C" int fn_007ea9d4(S* s, int k) { if (s->p) { s->p->b = 1; if (s->p->n > k) fn_001cf5a0(s->p, k); s->p->b = 0; } return 1; }
