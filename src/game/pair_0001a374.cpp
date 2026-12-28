#include "wkc2.h"
extern "C" int fn_00bc2fc0(const char*, const char*) __attribute__((pure)); extern "C" char g_0001a374_0[], g_0001a374_1[], g_0001a374_2[], g_0001a374_3[], g_0001a374_4[];
extern "C" {
extern "C" int fn_0001a374(const char* s) { if (!fn_00bc2fc0(s, g_0001a374_0)) return 4; if (!fn_00bc2fc0(s, g_0001a374_1)) return 14; if (!fn_00bc2fc0(s, g_0001a374_2)) return 2; if (!fn_00bc2fc0(s, g_0001a374_3)) return 15; return fn_00bc2fc0(s, g_0001a374_4) == 0 ? 6 : -1; }
}
