extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
typedef unsigned char u8; typedef unsigned short u16;
struct Cx_00b8a748 { u32 h[9]; u16 len, done; u64 total; u8 b[64]; };
static inline void cpy(u8* d, const u8* s, u32 n) { u32 i = 0; while (i < n) { d[i] = s[i]; i++; } }
#define cpo(d,o,s,n) { u32 nn = n; if (nn) cpy((d) + (o), s, nn); }
static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }
static inline void cqu16(u8* d, u16 o, const u8* s, u32 n) { if (n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; } }
static inline void cqu32(u8* d, u32 o, const u8* s, u32 n) { if (n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; } }
static inline void cqint(u8* d, int o, const u8* s, u32 n) { if (n) { for (u32 i = 0; i < n; i++) d[o + i] = s[i]; } }
extern "C" { static __attribute__((noinline)) void stub_fn_00b8a4b4(u8* p, Cx_00b8a748* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }
static inline void vc(void* d, const void* s, u32 n) { u8* a = (u8*)d; const u8* b = (const u8*)s; for (u32 i = 0; i < n; i++) a[i] = b[i]; }
static inline void vs(void* d, const void* s, u32 n) { signed char* a = (signed char*)d; const signed char* b = (const signed char*)s; for (u32 i = 0; i < n; i++) a[i] = b[i]; }
static inline void vz(void* d, u32 n) { u32* a = (u32*)d; for (u32 i = 0; i < n; i++) a[i] = 0; }
static inline void vb(void* d, u32 n) { u8* a = (u8*)d; for (u32 i = 0; i < n; i++) a[i] = 0; }
int f_00b8a748(Cx_00b8a748* c, const u8* p, u32 n) { u8 w[64]; if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; c->total += n; u32 t = n + c->len; while (t >= 64) { if (c->len) { u32 r = 64 - c->len; { u32 k = c->len; u8* d = w; const u8* s = c->b; for (u32 i = 0; i < k; i++) *d++ = *s++; } u16 o = c->len; if (r) cpy(w + o, p, r); p += r; c->len = 0; } else { vs(w, p, 64); p += 64; } t -= 64; stub_fn_00b8a4b4(w, c); } if (t) { cpo(c->b, c->len, p, t - c->len); } c->len = t; return 0; }
// as ._Z10f_00b8a748P11Cx_00b8a748PKhj 00b8a748
