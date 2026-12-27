#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; }; extern "C" void* fn_00bc2ee0(void*, const void*, __SIZE_TYPE__);
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct B8 { u8 b[8]; }; struct B2 { u8 b[2]; };
struct Dt { u8 b[968]; };
struct Em { char z[4096]; Dt d; };
extern "C" int fn_003a5c54(S* s, u8* buf, u32 size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end <= d) return 0; Hd h(14); u32 n = 8; u8* q = d; u8* z = d + 968; if (end > z) {  __builtin_memcpy(d, (char*)s + 4096, 968); h.len = 968; q = z; d = z; n = 968 + 8; } CPY(p, &h, 8); Tl t; d += 2; if (end > d) { CPY(q, &t, 2); q = d; n += 2; } *cur = q; if (used) *used = n; return 1; }
