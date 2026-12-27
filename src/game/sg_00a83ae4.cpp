#include "wkc2.h"
static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }
static inline s64 g2(const u16* k) { return (k[1] << 16) | ((s64)k[2] << 32) | k[0]; }
struct K3_00a83ae4 { u16 a, b, c; s64 get() const { return (b << 16) | ((s64)c << 32) | a; } bool bit(int n) const { return (get() >> n) & 1; } };
static inline s64 g3(const K3_00a83ae4* k) { return (k->b << 16) | ((s64)k->c << 32) | k->a; }
union Ku_00a83ae4 { struct { u16 a, b, c; } s; };
extern "C" { static int __attribute__((noinline)) stub_00a83444(u16*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00a8e368(int, int, int, int); }
void f_00a83ae4(const s16* ch, int n, const s8* d, const s8* c, const s8* f_, const s8* e, K3_00a83ae4* k) { const u16* q = (const u16*)k; s64 m = g(q[0], q[1], q[2]); if (m & 0x3000000) { for (int j = 0; j < n; j++) { int h = ch[j]; if (h >= 0) { int x = stub_00a83444((u16*)q, 24); int y = stub_00a83444((u16*)q, 25); fn_00a8e368(h, 14, x, y); } } } for (int i = 0; i < 4; i++) { if (m & (((s64)1 << (i + 26)) | ((s64)1 << (i + 30)) | ((s64)1 << (i + 34)))) { int p[5]; if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[0] = 0; p[1] = 0; } p[2] = stub_00a83444((u16*)q, i + 26); p[3] = stub_00a83444((u16*)q, i + 30); p[4] = stub_00a83444((u16*)q, i + 34); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 15, (int)p, 0); } } }
// as ._Z10f_00a83ae4PKsiPKaS2_S2_S2_P11K3_00a83ae4 00a83ae4
