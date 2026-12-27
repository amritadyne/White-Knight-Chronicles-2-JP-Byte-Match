#include "wkc2.h"
struct K { int k; u32 v; }; const K ta[3] = {{0, 1}, {2, 3}, {19, 1}};
extern "C" u32 fn_001ce1e4(int k) { for (u16 i = 0; ta[i].k != 19; i++) if (ta[i].k == k) return ta[i].v; return 0; }
