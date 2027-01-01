#include "wkc2.h"
struct E { s16 k; int v; };
static const E g_011ba518[145] = {{1, 0}}; /* the tables before this one: contents left out */
extern "C" { static const E* __attribute__((used)) stub_anchor_008272b0() { return g_011ba518; } }
static const E ta[] = {{0, 0}, {1, 1}, {25, 2}, {50, 3}, {75, 4}, {100, 5}, {125, 6}, {150, 7}, {265, 8}, {300, 9}, {325, 10}, {351, 12}, {266, 13}, {290, 40}, {291, 41}, {292, 42}, {293, 43}, {294, 44}, {295, 45}, {296, 46}, {-1, 0}};
extern "C" int fn_008272b0(int k) { for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e->v; return -1; }
