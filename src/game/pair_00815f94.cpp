#include "wkc2.h"
struct E { int k; float a[6]; }; const E ta[] = {{1, {50.0f, 79.46f, 79.16f, 50.0f, 0.0f, 6.0f}}, {2, {47.0f, 40.73f, -18.53f, 47.0f, 0.0f, -47.08f}}, {3, {70.31f, 46.77f, -16.67f, 70.31f, 1.12f, -48.67f}}, {0, {0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f}}};
extern "C" const E* fn_00815f94(int k) { for (const E* e = ta; e->k != 0; e++) if (e->k == k) return e; return 0; }
