#include "wkc2.h"
struct E { int k; int v; int z; }; static E g_01415328[20]; static inline E* fnd(int k) { for (E* p = g_01415328; p->k != -1; p++) if (p->k == k) return p; return 0; } static inline int ix(int k) { for (int i = 0; g_01415328[i].k != -1; i++) if (g_01415328[i].k == k) return i; return -1; }
extern "C" int fn_00147e48(void* s, int k) { E* p = g_01415328; for (int i = 0; p->k != -1; p++, i++) if (p->k == k) return p->v; return -1; }
