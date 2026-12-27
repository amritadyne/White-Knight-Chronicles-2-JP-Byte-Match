#include "wkc2.h"
#include "wkc2.h"
struct E { int k, a, b; }; struct L { E* p; int n; }; struct W4 { char z[196]; L l; }; extern W4* g_0150c460; typedef void (*F)(E*); extern F g_0143036c[];
extern "C" int fn_00942aac() { L* l = &g_0150c460->l; int n = l->n; for (int i = 0; i < n; i++) { E* e = &l->p[i]; g_0143036c[e->k](e); } l->n = 0; return 0; }
