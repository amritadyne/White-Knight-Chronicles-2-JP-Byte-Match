#include "wkc2.h"
struct E { s16 k; int v; };
static const E g_011ba518[132] = {{1, 0}}; /* the tables before this one: contents left out */
extern "C" { static const E* __attribute__((used)) stub_anchor_0082724c() { return g_011ba518; } }
static const E ta[] = {{0, 16}, {1, 19}, {2, 19}, {3, 18}, {4, 18}, {5, 17}, {6, 17}, {7, 24}, {8, 25}, {9, 26}, {10, 27}, {11, 27}, {-1, 0}};
extern "C" int fn_0082724c(int k) { if (k == -1) return -1; for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e->v; return -1; }
