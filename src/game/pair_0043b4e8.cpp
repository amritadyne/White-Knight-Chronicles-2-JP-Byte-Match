#include "wkc2.h"
static char pad_0043b4e8[8]; extern "C" void* stub_pad_0043b4e8() { return pad_0043b4e8; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_0043b4e8_9[]; } struct E { u8 a; u32 k; };
extern "C" {
extern "C" int fn_0043b4e8(void* s, u32 k) { static E t[7] = {{1, fn_000769b4(g_0043b4e8_9, "k001", 0, -1, 0, 0)}, {2, fn_000769b4(g_0043b4e8_9, "k002", 0, -1, 0, 0)}, {3, fn_000769b4(g_0043b4e8_9, "k003", 0, -1, 0, 0)}, {4, fn_000769b4(g_0043b4e8_9, "k004", 0, -1, 0, 0)}, {5, fn_000769b4(g_0043b4e8_9, "k005", 0, -1, 0, 0)}, {6, fn_000769b4(g_0043b4e8_9, "k101", 0, -1, 0, 0)}, {0, 0}}; for (E* e = t; e->a; e++) if (e->k == k) return e->a; return 0; }
}
