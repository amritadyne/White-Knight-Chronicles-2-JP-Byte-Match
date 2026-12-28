#include "wkc2.h"
extern "C" struct E { int k; int z; int v; }; extern "C" { E g_00147dec_0[32]; } static inline E* fd(u32 k) { for (E* e = g_00147dec_0; e->k != -1; e++) if (e->k == k) return e; return 0; } extern "C" { int fn_00147dec(void* s, int k) { const E* e = fd(k); if (e) return e->v; return -1; } }
