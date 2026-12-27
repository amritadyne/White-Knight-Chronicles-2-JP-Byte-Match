#include "wkc2.h"
typedef long long s64; struct Mk { u16 a, b, c; }; struct Rs { Mk m_0, m_6; s16 r[32]; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }
static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | (a | ((s64)c << 32)); } static inline void o(u16& a, u16& b, u16& c, s64 v) { s64 t = ((b << 16) | ((s64)c << 32) | a) | v; a = t; b = t >> 16; c = t >> 32; }
#define GM(m) g((m).a, (m).b, (m).c)
#define OM(m, v) o((m).a, (m).b, (m).c, v)
void f(Rs* p, int n, int v) { if ((u32)(n - 38) <= 23) { if ((u32)(n - 6) > 31) *(&((s16*)p)[n]) = v; return; } if ((u32)(n - 6) > 31) return; s16* q = &((s16*)p)[n]; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n); }
// as ._Z1fP2Rsii 00a83318
