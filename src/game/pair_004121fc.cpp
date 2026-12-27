#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 x : 8; u32 len : 24; Hd() {} void init(bool c) { tag = 0xfffe; len = 0; cmd = c;} Hd(int c) { __builtin_memset(this, 0, 8); } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; }; extern "C" void* fn_00bc2ee0(void*, const void*, __SIZE_TYPE__);
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct B8 { u8 b[8]; }; struct B2 { B2() {} u8 b[2]; };
extern "C" { extern int g_any; static int __attribute__((noinline)) stub_00410fc4(S* s, u8* b, u32 n, u8** c, u32* u) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b), "r"(n), "r"(c), "r"(u)); return r; }
static int __attribute__((noinline)) stub_00411c7c(S* s, u8* b, u32 n, u8** c, u32* u) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b), "r"(n), "r"(c), "r"(u)); return r; }
}
extern "C" int fn_004121fc(S* s, u8* buf, int size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; if ((8 + p) >= end) return 0; u32 m; u8* q = (8 + p); m = 0; stub_00410fc4(s, buf, size, &q, &m); u32 k = m; stub_00411c7c(s, buf, size, &q, &m); k += m;  Hd h(0); h.tag = 0xfffe; h.len = k; h.cmd = 0xf1; h.x = 0xff; int n = 8 + k; CPY(p, &h, 8); Tl t; u8* y = 2 + q; if (end > y) { CPY(q, &t, 2); q = y; n = 2 + n; } *cur = q; if (used) *used = n; return 1;}
