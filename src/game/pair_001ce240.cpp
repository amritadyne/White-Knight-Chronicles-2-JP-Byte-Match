#include "wkc2.h"
struct E { int k; u32 v; }; const E ta[3] = {{0, 1}, {2, 3}, {7, 1}};
extern "C" u32 fn_001ce240(int k) { for (const E* e = ta; e->k != 7; e++) if (e->k == k) return e->v; return 14; }
