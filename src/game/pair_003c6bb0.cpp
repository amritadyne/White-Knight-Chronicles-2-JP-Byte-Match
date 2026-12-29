#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; };
extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
extern u8 g_0152df4d; static inline u32 lim() { return g_0152df4d ? 0x480000 : 0x680000; } static inline u32 mn(u32 a, u32 b) { return a > b ? b : a; }
struct T { u32 k0; u8* k4; u8* k8; };
extern "C" int fn_003c6bb0(T* s, u8* buf, u32 size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end < d) return 0; Hd h(0); CPY(&h, p, 8); if (s->k8) *s->k8 = 0; u8* q; u8* e; u32 n; q = d; e = d; n = 8; { u32 len = h.len; u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z) { if (h.tag == 0xfffe) { if (h.cmd == 38) { if (lim() >= len) { if (s->k4) { { u8* o = s->k4; __builtin_memset(o, 0, 1); } CPY(s->k4, d, mn(len, 1)); } } } } n = h.len + 8; q = (u8*)z; e = (u8*)z; } } Tl t; u8* y = (u8*)((u32)e + 2); if (end >= y) { CPY(&t, q, 2); q = y; n += 2; } *cur = q; if (used) *used = n; return 1; }
