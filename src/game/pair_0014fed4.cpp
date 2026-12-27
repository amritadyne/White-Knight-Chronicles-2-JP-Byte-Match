#include "wkc2.h"
struct E { int k; u32 v; }; extern E ta[];
extern "C" u32 fn_0014fed4(int k, u32 d) { for (const E* e = ta; e->k; e++) if (e->k == k) return e->v; return d; }
