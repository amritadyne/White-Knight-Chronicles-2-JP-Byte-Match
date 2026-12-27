#include "wkc2.h"
struct E { int k, v; }; struct K { char p[316]; E e[512]; E* g(int i) { return &e[i]; } };
extern "C" E* fn_0014c3e0(K* k, int v) {  int i = 0; while (i < 512) { E* e = k->g(i++); if (e->k == 0) { e->k = v; return e; } } return 0; }
