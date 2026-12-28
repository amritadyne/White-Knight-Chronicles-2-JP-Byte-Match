#include "wkc2.h"
#include "wkc2.h"
extern "C" int fn_00bc2f00(const char*);
extern "C" int fn_00132050(int* o, const u8* s) { if (s) { int n = fn_00bc2f00((const char*)s); if (n && n <= 10) { *o = 0; int m = 1; for (int i = n - 1; i >= 0; i--) { if ((u8)(s[i] - 48) > 9) return 0; *o += (s[i] & 15) * m; m *= 10; } return 1; } } return 0; }
