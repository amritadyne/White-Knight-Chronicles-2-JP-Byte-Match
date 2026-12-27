#include "wkc2.h"
static int tk[8]; static u32 tv[8];
static inline int find(int k) { for (int i = 0; i < 8; i++) if (tk[i] == k) return i; return -1; }
extern "C" u32 fn_0002e954(void*, int k) { if (!k) return 0; int i = find(k); if (i < 0) i = 0; return tv[i]; }
