#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; };
extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
extern u8 g_0152df4d; static inline u32 lim() { return g_0152df4d ? 0x480000 : 0x680000; } static inline u32 mn(u32 a, u32 b) { return a > b ? b : a; }
struct B { u8 b; B() : b(0) {} B(int x) { b = x; } void c() { b = 0; } }; struct B2 { u8 b; }; union V1 { u8 b; bool f; }; struct F1 { u8 f:1; u8 g:7; }; struct T { u32 k0; u32 a[5]; B2 f; };
extern "C" int fn_003f07f4(T* s, u8* buf, u32 size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end < d) return 0; Hd h(0); CPY(&h, p, 8); *(volatile u8*)&s->f.b = 0; u8* q; u8* e; u32 n; q = d; e = d; n = 8; { u32 len = h.len; u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z) { if (h.tag == 0xfffe) { if (h.cmd == 36) { if (lim() >= len) { __builtin_memset(s->a, 0, 20); CPY(s->a, d, mn(len, 20)); } } } n = h.len + 8; q = (u8*)z; e = (u8*)z; } } Tl t; u8* y = e + 2; if (end >= y) { CPY(&t, q, 2); q = y; n += 2; } *cur = q; if (used) *used = n; return 1; }
