#include "wkc2.h"
extern "C" int fn_00bc2fc0(const char*, const char*); static const char* g_0046e524_0[] = { "dummy", "a", 0 }; static const char* g_0046e524_1[] = { "dummy", "b", 0 };
extern "C" {
extern "C" void fn_0046e524(u8* s, const char* n) { for (u8 i = 0; g_0046e524_0[i]; i++) if (fn_00bc2fc0(n, g_0046e524_0[i]) == 0) { s[0] = i; return; } for (u8 i = 0; g_0046e524_1[i]; i++) if (fn_00bc2fc0(n, g_0046e524_1[i]) == 0) { s[1] = i; return; } }
}
