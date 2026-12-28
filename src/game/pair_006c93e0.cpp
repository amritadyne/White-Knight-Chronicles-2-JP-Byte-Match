#include "wkc2.h"
static const u32 padc_006c93e0[304] = {1, 2, 3, 4}; extern "C" const void* stub_padc_006c93e0() { return padc_006c93e0; } extern "C" { extern char g_006c93e0_9[]; int fn_00bc3120(char*, const char*, ...); char* fn_00bc3200(char*, const char*); u32 fn_000769b4(const char*, const char*, int, int, int, int); } extern "C" static u32 __attribute__((noinline)) stub_006ae4f0(void* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" u32 fn_006c93e0(void* s, int k) { char t[256] = "help_message_00"; char b[32] = {0}; fn_00bc3120(b, "%02d", (short)(k + 1)); fn_00bc3200(t, b); return stub_006ae4f0(s, fn_000769b4(g_006c93e0_9, t, 0, -1, 0, 0)); }
}
