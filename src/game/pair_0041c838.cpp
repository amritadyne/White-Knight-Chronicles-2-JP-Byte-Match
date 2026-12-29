#include "wkc2.h"
union Hd { struct { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; }; u8 b[8]; Hd() {} Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; 
extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
struct S { void* vt; void* data; };
struct V { virtual void a(); virtual void b(); virtual int f(u8*, u32, u8**, u32*); }; struct T1 { char p[256]; V* k256; char q[24]; V* k284; }; struct T3 { u32 a, b; T1* k8; }; struct W0 { char p[108]; T3* k108; }; extern W0* g_014a54b8;
extern "C" int fn_0041c838(S* s, u8* buf, u32 size, u8** cur, u32* used) { if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end <= d) return 0; Hd h; u8* q; u32 l; q = d; h.len = 0; h.tag = 0xfffe; h.cmd = 243; l = 0; V* a = g_014a54b8->k108->k8->k256; V* b = g_014a54b8->k108->k8->k284; a->f(buf, size, &q, &l); u32 m = l; b->f(buf, size, &q, &l); m += l; h.len = m; u32 n = m + 8; CPY(p, &h, 8); Tl t; u8* y = q + 2; if (end > y) { CPY(q, &t, 2); q = y; n += 2; } *cur = q; if (used) *used = n; return 1; }
