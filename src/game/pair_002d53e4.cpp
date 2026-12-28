#include "wkc2.h"
extern "C" { u32 fn_00bc2f00(const char*); void* fn_00bc2ee0(void*, const void*, u32); } extern "C" static u32 __attribute__((noinline, pure)) stub_002d4bb0(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_002d4ba8(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_002d51d0(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_002d53e4(void* s, u32* o, const char* n) { u32 p = stub_002d4bb0(s); u32 l = fn_00bc2f00(n) + 1; *o = stub_002d4ba8(s); stub_002d51d0(s, l); fn_00bc2ee0((void*)p, n, l); }
}
