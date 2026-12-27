#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} void init(bool c) { tag = 0xfffe; len = 0; cmd = c;} Hd(int c) { len = 0; cmd = c; tag = 0xfffe;} }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; }; extern "C" void* fn_00bc2ee0(void*, const void*, __SIZE_TYPE__);
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct B8 { u8 b[8]; }; struct B2 { u8 b[2]; };
extern "C" { extern int g_any; int fn_003ef618(void*, u8*, u32, u8**, u32*, int); }
extern "C" int fn_003abbac(S* s, u8* buf, int size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; if ((8 + p) >= end) return 0; u32 m; u8* q = (8 + p); m = 0; Hd h(12);  fn_003ef618((char*)s + 3884, buf, size, &q, &m, 1); u32 k = m; fn_003ef618((char*)s + 3920, buf, size, &q, &m, 2); k += m;  int n = 8 + k; h.len = k; CPY(p, &h, 8); Tl t; u8* y = 2 + q; if (end > y) { CPY(q, &t, 2); q = y; n = 2 + n; } *cur = q; if (used) *used = n; return 1;}
