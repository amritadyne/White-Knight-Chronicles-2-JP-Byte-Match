#include "wkc2.h"
static char pad_00167328[24]; extern "C" void* stub_pad_00167328() { return pad_00167328; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); extern char g_00167328_1[]; }
extern "C" {
extern "C" u32 fn_00167328() { static u32 h = fn_000769b4(g_00167328_1, "edit_rig.hpk", 0, -1, 0, 0); return h; }
}
