#include "wkc2.h"
static const u32 padc_006ca96c[368] = {1, 2, 3, 4}; extern "C" const void* stub_padc_006ca96c() { return padc_006ca96c; } struct T_ { u64 a; u32 b; char c[244]; }; extern "C" { extern char g_006ca96c_9[]; int fn_00bc3120(char*, const char*, ...); char* fn_00bc3200(char*, const char*); u32 fn_000769b4(const char*, const char*, int, int, int, int); } extern "C" static u32 __attribute__((noinline)) stub_006ae4f0(void* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" u32 fn_006ca96c(void* s, short k) { char t[256] = "help_page_0"; char b[32] = {0}; fn_00bc3120(b, "%02d", k); fn_00bc3200(t, b); return stub_006ae4f0(s, fn_000769b4(g_006ca96c_9, t, 0, -1, 0, 0)); }
}
