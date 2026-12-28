// flags: -O2
#include "wkc2.h"
struct Qh; extern "C" { bool fn_00bcddd0(const char*, int); void* fn_00bc80a0(void*, int, u32); int fn_010591c8(Qh*); int fn_01059168(u32, void*, void*, int, u32, u32); }
static int __attribute__((noinline)) stub_00ae2acc(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Qh* f(void* e, u32 n, void* b, int sz) { unsigned long long h__ = (u32)b; if (!(sz == (int)stub_00ae2acc(n))) fn_00bcddd0("edgezlib_inflate_queue.cpp:121 (bufferSize == edgeZlibGetInflateQueueSize(n))", 0);if (!(sz == (int)(n * 32 + 128))) fn_00bcddd0("edgezlib_inflate_queue.cpp:122 (bufferSize == (128 + n * 32))", 0);if (!(((u32)b & 127) == 0)) fn_00bcddd0("edgezlib_inflate_queue.cpp:123 ((((uint32_t)pBuffer) & 0x7F) == 0)", 0); fn_00bc80a0(b, 0, sz); int ret = (e == 0 || ((u32)e & 127) != 0) ? 1 : fn_01059168((u32)e | 1, b, (char*)((void*)(u32)h__) + 128, 32, n, 3); if (!(0 == ret)) fn_00bcddd0("edgezlib_inflate_queue.cpp:137 (0 == ret)", 0); Qh* q = (Qh*)b; ret = fn_010591c8(q); if (!(0 == ret)) fn_00bcddd0("edgezlib_inflate_queue.cpp:140 (0 == ret)", 0); return q; }
// as ._Z1fPvjS_i 00ae30c0
