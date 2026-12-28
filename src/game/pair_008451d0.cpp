#include "wkc2.h"
static char pad_008451d0[112]; extern "C" void* stub_pad_008451d0() { return pad_008451d0; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_008451d0_9[]; } extern "C" static u32 __attribute__((noinline)) stub_0083f810(void* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" u32 fn_008451d0(void* s, int i) { static u32 t[6] = {fn_00bc86f0(g_008451d0_9, "sm_list_item", 0, -1, 0, 0), fn_00bc86f0(g_008451d0_9, "sm_war_mes24", 0, -1, 0, 0), fn_00bc86f0(g_008451d0_9, "sm_list_price", 0, -1, 0, 0), fn_00bc86f0(g_008451d0_9, "sm_tf_word_02", 0, -1, 0, 0), fn_00bc86f0(g_008451d0_9, "sm_help06", 0, -1, 0, 0), fn_00bc86f0(g_008451d0_9, "sm_hapi_word_15", 0, -1, 0, 0)}; return stub_0083f810(s, t[i]); }
}
