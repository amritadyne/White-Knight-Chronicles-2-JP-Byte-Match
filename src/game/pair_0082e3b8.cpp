#include "wkc2.h"
static char pad_0082e3b8[184]; extern "C" void* stub_pad_0082e3b8() { return pad_0082e3b8; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_0082e3b8_9[]; } struct S2 { u32 z; u32 id; int st; };
extern "C" {
extern "C" int fn_0082e3b8(S2* s) { static u32 k = fn_00bc86f0(g_0082e3b8_9, "qs0002", 0, -1, 0, 0); if (!s) return 0; if (s->st == 2 || s->st == 3 || s->st == 7 || s->st == 8) return 1; return s->id == k; }
}
