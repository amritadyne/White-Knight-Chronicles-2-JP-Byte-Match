#include "wkc2.h"
struct E { int k; u32 v; }; const E ta[] = {{0, 6}, {1, 7}, {2, 9}, {3, 8}, {4, 10}, {5, 11}, {6, 12}, {7, 14}};
extern "C" u32 fn_001ce240(int k) { for (const E* e = ta; e->k != 7; e++) if (e->k == k) return e->v; return 14; }
