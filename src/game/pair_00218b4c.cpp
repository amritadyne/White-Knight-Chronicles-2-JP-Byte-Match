#include "wkc2.h"
static char pad_00218b4c[520]; extern "C" void* stub_pad_00218b4c() { return pad_00218b4c; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_00218b4c_9[]; } 
extern "C" {
extern "C" u32 fn_00218b4c(const char* s) { int h = fn_000769b4(g_00218b4c_9, s, 0, -1, 0, 0); static int t[5] = {fn_000769b4(g_00218b4c_9, "STAND", 0, -1, 0, 0), fn_000769b4(g_00218b4c_9, "IDLE", 0, -1, 0, 0), fn_000769b4(g_00218b4c_9, "WALK", 0, -1, 0, 0), fn_000769b4(g_00218b4c_9, "DASH", 0, -1, 0, 0), fn_000769b4(g_00218b4c_9, "TALK", 0, -1, 0, 0)}; for (int i = 0; i < 5; i++) if (t[i] == h) return i; return 5; }
}
