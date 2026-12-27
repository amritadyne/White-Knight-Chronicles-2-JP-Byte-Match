#include "wkc2.h"
struct E { int k, a, b; }; static E ta[4];
extern "C" E* fn_0073099c(int x) { for (E* e = ta; e->k; e++) if (e->k == x) return e; return 0; }
