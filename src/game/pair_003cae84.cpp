#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; union Tl { u16 v; u8 b[2]; Tl() { v = 0xfeff; } }; 
extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct S { void* vt; void* data; };
extern "C" int fn_003cae84(S* s, u8* buf, u32 size, u8** cur, u32* used, const void* o) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; Hd h(45); __builtin_memset(&h, 0, 8); u8* d = p + 8; if (end <= d) return 0; h.tag = 0xfffe; h.cmd = 45; u8* q; u8* e; u32 n;  void* v = s->data; q = d; e = d; n = 8; if (v) { u32 l = 0; u32 g = (u32)end; u32 z = (u32)d + 24576; if (g > z) { CPY(d, o, 24576); h.len = 24576; q = (u8*)z; e = (u8*)z; l = 24576; } n += l; } CPY(p, &h, 8); Tl t; u32 y = (u32)e + 2; if (end > (u8*)y) { CPY(q, &t, 2); q = (u8*)y; n += 2; } *cur = q; if (used) *used = n; return 1; }
