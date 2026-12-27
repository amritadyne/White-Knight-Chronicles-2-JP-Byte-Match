extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
typedef unsigned char u8; typedef unsigned short u16;
struct Cx_00b8ae2c { u32 h[5]; u16 len, done; u64 total; u8 b[64]; };
static inline void cpy(u8* d, const u8* s, u32 n) { u32 i = 0; while (i < n) { d[i] = s[i]; i++; } }
#define cpo(d,o,s,n) { u32 nn = n; if (nn) cpy((d) + (o), s, nn); }
static inline void cp(u8* d, const u8* s, u32 n) { for (u32 i = 0; i < n; i++) d[i] = s[i]; }
extern "C" { static __attribute__((noinline)) void stub_fn_00b8abe8(Cx_00b8ae2c* c, u8* p) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }
int f_00b8ae2c(Cx_00b8ae2c* c, const u8* p, u32 n) { if (!c || !p) return 0x80f00001; if (c->done) return 0x80f00007; c->total += n; u32 t = n + c->len; while (t >= 64) { if (c->len) { u32 r = 64 - c->len; cpo(c->b, c->len, p, r); p += r; c->len = 0; } else { cpo(c->b, 0, p, 64); p += 64; } t -= 64; stub_fn_00b8abe8(c, c->b); } if (t) { cpo(c->b, c->len, p, t - c->len); } c->len = t; return 0; }
// as ._Z10f_00b8ae2cP11Cx_00b8ae2cPKhj 00b8ae2c
