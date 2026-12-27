#include "wkc2.h"
struct E { int k, a; }; const E ta[3] = {{0, 1}, {2, 3}, {-1, 1}};
extern "C" const E* fn_009253a8(int k) { for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e; return 0; }
