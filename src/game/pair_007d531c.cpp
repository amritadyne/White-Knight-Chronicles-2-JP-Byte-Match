#include "wkc2.h"
struct S { char p[188]; int k; }; struct E { u8 v, k; }; const E ta[] = {{0, 1}, {7, 2}, {0, 3}, {1, 4}, {2, 5}, {3, 6}, {5, 7}, {6, 8}, {4, 9}, {9, 10}, {8, 11}, {0, 12}, {0, 13}, {0, 14}, {0, 15}, {0, 0}};
extern "C" int fn_007d531c(S* s) { int k = s->k; for (const E* e = ta; e->k; e++) if (e->k == k) return e->v; return 0; }
