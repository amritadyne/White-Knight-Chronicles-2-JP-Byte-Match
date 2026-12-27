#include "wkc2.h"
struct E { int k, a[6]; }; const E ta[3] = {{1, 1}, {2, 3}, {0, 1}};
extern "C" const E* fn_00815f94(int k) { for (const E* e = ta; e->k != 0; e++) if (e->k == k) return e; return 0; }
