#include "wkc2.h"
enum K { K0, K1, K2, K3 }; struct G { char p[240]; u32 n; char q[92]; int* a; int* b; int* c; int* d; }; extern G* g_00a13504_0;
extern "C" K fn_00a13504(u32 i, int a, int b, int c, int d) { G* g = g_00a13504_0; if (i >= g->n) return K3; g->a[i] = a; g->b[i] = b; g->c[i] = c; g->d[i] = d; return K0; }
