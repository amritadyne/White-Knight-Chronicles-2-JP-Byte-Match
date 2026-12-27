#include "wkc2.h"
struct E { s16 k; int v; };
static const E t0[145] = {{1, 1}};
extern "C" { static const E* __attribute__((used)) stub_anchor_008272b0() { return t0; } }
static const E ta[3] = {{0, 1}, {2, 3}, {-1, 1}};
extern "C" int fn_008272b0(int k) { for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e->v; return -1; }
