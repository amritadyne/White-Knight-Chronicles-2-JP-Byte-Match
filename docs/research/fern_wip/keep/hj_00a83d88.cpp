#include "wkc2.h"
static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }
static inline s64 g2(const u16* k) { return (k[1] << 16) | ((s64)k[2] << 32) | k[0]; }
struct K3 { u16 a, b, c; s64 get() const { return (b << 16) | ((s64)c << 32) | a; } bool bit(int n) const { return (get() >> n) & 1; } };
static inline s64 g3(const K3* k) { return (k->b << 16) | ((s64)k->c << 32) | k->a; }
union Ku { struct { u16 a, b, c; } s; };
extern "C" { u32 fn_00a83444(u16*, int); void fn_00a8e368(int, int, int, int); }
void f(const s16* ch, int n, const s8* a, const s8* b, const u16* k) { const u16* q = (const u16*)k;  s64 m = ((K3*)q)->get(); for (int i = 0; i < 4; i++) { if ((m >> (i + 20)) & 1) { int o = a[i]; if (b) o += b[i]; int p[4]; p[0] = o; p[1] = fn_00a83444((u16*)k, i + 20); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 9, (int)p, 0); } } }
// as ._Z1fPKsiPKaS2_PKt 00a83d88
