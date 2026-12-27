#include "wkc2.h"
struct E { int k, a, b; }; const E ta[3] = {{0, 1, 1}, {2, 3, 3}, {-1, 1, 1}};
extern "C" const E* fn_00925360(void*, int k) { for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e; return 0; }
