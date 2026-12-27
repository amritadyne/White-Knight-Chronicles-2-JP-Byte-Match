#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} void init(bool c) { tag = 0xfffe; len = 0; cmd = c;} Hd(int c) { tag = 0xfffe; cmd = c; len = 0;} }; struct Tl { s16 v; Tl() { v = 0xfeff; } }; struct S { S() {} void* vt; void* data; }; extern "C" void* fn_00bc2ee0(void*, void*, __SIZE_TYPE__);
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct B8 { u8 b[8]; }; struct B2 { B2() {} u8 b[2]; };
extern "C" { extern int g_any; static int __attribute__((noinline)) stub_003fb07c(S* s, u8* b, u32 n, u8** c, u32* u) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b), "r"(n), "r"(c), "r"(u)); return r; }
static int __attribute__((noinline)) stub_00400e28(S* s, u8* b, u32 n, u8** c, u32* u) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b), "r"(n), "r"(c), "r"(u)); return r; }
static u8 __attribute__((noinline)) stub_003f9fe4(S* s, s16 b) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b)); return r; }
static int __attribute__((noinline)) stub_00400b40(S* s, int b, int c) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b), "r"(c)); return r; }
static bool __attribute__((noinline)) stub_003f9ff8(S* s, int b) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(b)); return r; }
}
extern "C" int fn_00401118(S* s, u8* buf, int size, u8** cur, u32* used) { if (used != 0) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; if ((buf + size) <= (8 + p)) return 0; u32 m; Hd h(4); u8* q = p + 8; u8 on = stub_003f9fe4(s, 0); if (on) { stub_00400b40(s, 1, 0); stub_003f9ff8(s, 0); } m = 0;  stub_003fb07c(s, buf, size, &q, &m); u64 k = m; stub_00400e28(s, buf, size, &q, &m); k = k + m;  int n = k + 8; h.len = k; CPY(p, &h, 8); u8* y = q + 2; Tl t; if ((buf + size) > y) { CPY(q, &t, 2); q = y; n = 2 + n; } *cur = q; if (used) *used = n; if (on != 0) { stub_00400b40(s, 0, 0); stub_003f9ff8(s, 1); } return 1;}
