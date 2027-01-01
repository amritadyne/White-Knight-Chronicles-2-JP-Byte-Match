#include "wkc2.h"
struct E { s16 k; int v; }; static const E g_011ba518[132] = {{1, 0}}; /* identifiers and their numbers: the rest left out */
extern "C" int fn_008271f8(int k) { for (const E* e = g_011ba518; e->k != -1; e++) if (e->k == k) return e->v; return -1; }
