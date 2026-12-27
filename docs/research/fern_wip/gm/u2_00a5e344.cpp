#include "wkc2.h"
struct Hq { int m_0; void* m_4; };
extern "C" int fn_00a3fc2c(Hq**);
int f(Hq* h) { if (h && h->m_4) { h->m_4 = 0; if (!fn_00a3fc2c((Hq**)((u32)&h & ~15))) return 0; } return -21; }
// as ._Z1fP2Hq 00a5e344
