#include "wkc2.h"
struct Bu { u8* a; u32 b; };
extern "C" int fn_00a40438(u8*, u16);
int f(Bu* p, u32 n) { u8* q; if (!(!p || !(q = p->a) || p->b <= 3 || n > 8) && fn_00a40438(q, n) == 0) { if (fn_00a40438(q + 2, 0) == 0) return 4; } return -1; }
// as ._Z1fP2Buj 00a771a0
