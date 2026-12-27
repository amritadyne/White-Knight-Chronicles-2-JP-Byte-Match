#include "wkc2.h"
struct E { s16 k; int v; }; const E ta[3] = {{1, 1}, {2, 3}, {-1, 1}};
extern "C" int fn_008271f8(int k) { for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e->v; return -1; }
