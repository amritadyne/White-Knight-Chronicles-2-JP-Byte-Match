#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct S { char p[8360]; int k8360; char q[8516-8364]; char k8516[372]; char k8888[256]; char k9144[256]; char k9400[256]; char k9656[128]; };
extern "C" { extern const char g_011f9318[]; extern const char g_011f9340[]; extern const char g_011f9350[]; void* fn_00bc80a0(void*, int, u32); int fn_00bc8890(char*, const char*, ...); u8 fn_00bc9710(const char*); void fn_00bc9720(char*, const char*, int); u32 fn_00bc8710(const char*); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_008f93a0(S* a0, void* a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }

static inline void cat(char* d, const char* s, int n) { __builtin_memcpy(d + fn_00bc8710(d), s, n); }
extern "C" int fn_008fb0bc(S* s, u16 id) { char f[256]; fn_00bc80a0(f, 0, 256); fn_00bc8890(f, g_011f9318, id); if (!fn_00bc9710(f)) return 0; char n[128] = {0}; fn_00bc8890(n, g_011f9340, id); stub_008f93a0(s, s->k8516); fn_00bc80a0(s->k8888, 0, 256); fn_00bc80a0(s->k9656, 0, 128); fn_00bc9720(s->k8888, f, 256); fn_00bc9720(s->k9656, n, 128); fn_00bc80a0(s->k9144, 0, 256); fn_00bc80a0(s->k9400, 0, 256); fn_00bc8890(s->k9144, g_011f9350, id); fn_00bc8890(s->k9400, g_011f9350, id); cat(s->k9144, ".p3img", 7); cat(s->k9400, ".p3igg", 7); s->k8360 = 128; return 1; }