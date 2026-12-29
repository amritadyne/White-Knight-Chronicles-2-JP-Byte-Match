#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; };
extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct T { char p[8]; u16 h8; char q[14]; void* v; };
extern "C" int fn_003e64b8(T* s, u8* buf, u32 size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end <= d) return 0; u8* q; u8* e; u32 n; Hd h(26); void* v = s->v; q = d; e = d; n = 8; if (v) { u32 l = 0; int k = s->h8 * 2; u32 g = (u32)end; u32 z = (u32)d + k; if (g > z) { CPY(d, v, k); h.len = k; q = (u8*)z; e = (u8*)z; l = k; } n += l; } CPY(p, &h, 8); Tl t; u32 y = (u32)e + 2; if (end > (u8*)y) { CPY(q, &t, 2); q = (u8*)y; n += 2; } *cur = q; if (used) *used = n; return 1; }
