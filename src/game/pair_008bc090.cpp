#include "wkc2.h"
struct E { int k, v; }; static E t0[60];
extern "C" { static E* __attribute__((used)) stub_anchor_008bc090() { return t0; } }
static E ta[30];
extern "C" E* fn_008bc090(void* z, int k) { for (E* e = ta; e->k != -1; e++) if (e->k == k) return e; return 0; }
