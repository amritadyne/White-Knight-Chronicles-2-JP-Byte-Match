#include "wkc2.h"
extern "C" extern u32 g_004a3fec_0; struct S { char p[4148]; bool a; bool b; bool c; bool d; bool e; bool f; u8 g; void clr() { a = 0; b = 0; c = 0; d = 0; e = 0; f = 0; g = 0; } }; extern "C" static int __attribute__((noinline)) stub_0049da70(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_0049da8c(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_0049daa8(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_0049dac4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_0049dae0(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_0049dafc(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_004a3a68(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_004a3fec(S* s) { g_004a3fec_0 = 0; stub_0049da70(s); stub_0049da8c(s); stub_0049daa8(s); stub_0049dac4(s); stub_0049dae0(s); stub_0049dafc(s); s->clr(); return stub_004a3a68(s); }
}
