#include "wkc2.h"
extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_0041afc8_9[]; } extern "C" char* fn_00bc2f10(char*, const char*, u32); struct N { u32 z[2]; char n[32]; u32 h; }; extern "C" static N* __attribute__((noinline, pure)) stub_004129fc(void* p0, int p1) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_0041afc8(void* s, int a, const char* n) { N* o = stub_004129fc(s, a); if (o) { fn_00bc2f10(o->n, n, 31); o->n[31] = 0; o->h = fn_000769b4(g_0041afc8_9, n, 0, -1, 0, 0); } }
}
