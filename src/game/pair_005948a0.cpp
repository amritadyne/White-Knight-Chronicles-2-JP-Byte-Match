#include "wkc2.h"
#include "wkc2.h"
static inline u32 sw(u32 x) { return ((x << 24) | ((x & 0xff00) << 8)) | (((x >> 8) & 0xff00) | (x >> 24)); }
static inline u16 sh(u16 x) { return (x << 8) | (x >> 8); }
static inline void sp(u32* d, const u32* s) { u32 x = *s; *d = ((x << 24) | ((x & 0xff00) << 8)) | (((x >> 8) & 0xff00) | (x >> 24)); }
static inline void hp(u16* d, const u16* s) { u16 x = *s; *d = (x << 8) | (x >> 8); }
struct V { float x, y, z; }; struct S { u32 a, b, c, d; V v; u8 e, f; };
extern "C" { static void __attribute__((noinline)) stub_0059393c(V* p0, const V* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_005948a0(S* d, const S* s) { sp(&d->a, &s->a); sp(&d->c, &d->c); sp(&d->b, &s->b); d->e = s->e; d->f = s->f; stub_0059393c(&d->v, &s->v); }
