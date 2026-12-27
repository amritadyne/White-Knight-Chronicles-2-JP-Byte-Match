#include "wkc2.h"
static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }
static inline s64 g2(const u16* k) { return (k[1] << 16) | ((s64)k[2] << 32) | k[0]; }
struct K3_00a83d88 { u16 a, b, c; s64 get() const { return (b << 16) | ((s64)c << 32) | a; } bool bit(int n) const { return (get() >> n) & 1; } };
static inline s64 g3(const K3_00a83d88* k) { return (k->b << 16) | ((s64)k->c << 32) | k->a; }
union Ku_00a83d88 { struct { u16 a, b, c; } s; };
static inline s8 sb(const s8* b, int i) { return b ? b[i] : 0; }
extern "C" { static int __attribute__((noinline)) stub_00a83444(u16*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00a8e368(int, int, int, int); }
void f_00a83d88(const s16* ch, int n, const s8* a, const s8* b, u16* k) { s64 m = g2(k); int p[4]; for (int i = 0; i < 4; i++) { if ((m >> (i + 20)) & 1) { s8 x = a[i]; int y = 0; if (b) y = b[i]; p[0] = y + x; p[1] = stub_00a83444(k, i + 20); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 9, (int)p, 0); } } }
// as ._Z10f_00a83d88PKsiPKaS2_Pt 00a83d88
