#include "wkc2.h"
struct E { int z[4]; u64 a : 58; bool b : 1; u64 c : 5; char p[704]; }; struct P { char p[288]; E e[40]; }; struct G { char p[156]; P* q; }; struct H { char p[31393]; u8 n; };
extern H* g_014dcb38; extern G* g_014fae3c; extern "C" void fn_0003fab4(void*, int); 
extern "C" int fn_003473a4(void* s, int n) { if (n > 0) { int k = g_014dcb38->n; if (k <= 0) { E* e = g_014fae3c->q->e; for (int i = 0; i < 40; i++, e++) if (e->b) { k++; break; } } fn_0003fab4(s, k); return 1; } return 0; }
