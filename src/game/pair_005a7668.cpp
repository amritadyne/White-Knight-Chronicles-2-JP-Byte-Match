#include "wkc2.h"
extern "C" { extern char g_005a7668_9[]; int fn_000769b4(void*, u32, int, int, int, int); bool fn_0055b318(u32); int fn_00558c98(u32); extern const char* const g_005a7668_1[]; } static char pad_005a7668[1160]; extern "C" void* stub_pad_005a7668() { return pad_005a7668; } static int ids[2];
extern "C" {
extern "C" int fn_005a7668(void* s) { u32 p = (u32)s; if (s && fn_0055b318(p)) for (int i = 0; i < 2; i++) { if (!ids[i]) ids[i] = fn_000769b4(g_005a7668_9, (u32)g_005a7668_1[i], 0, -1, 0, 0); if (fn_00558c98(p) == ids[i]) return 1; } return 0; }
}
