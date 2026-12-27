#include "wkc2.h"
typedef long long s64; struct Mk_00aa733c { u16 a, b, c; }; struct Rs_00aa733c { union { struct { Mk_00aa733c m_0, m_6; s16 r[32]; }; s16 w[38]; }; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }
static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; } static inline void o(u16& a, u16& b, u16& c, s64 v) { s64 t = ((b << 16) | ((s64)c << 32) | a) | v; a = t; b = t >> 16; c = t >> 32; }
#define GM(m) g((m).a, (m).b, (m).c)
#define OM(m, v) o((m).a, (m).b, (m).c, v)
static inline void cp(Rs_00aa733c* d, const Rs_00aa733c* q, s64 k, s64 j) { for (int i = 6; i < 38; i++) if (((k >> i) & 1) && ((j >> i) & 1)) d->w[i] = q->w[i]; }
void f_00aa733c(Rs_00aa733c* d, Rs_00aa733c* q) { s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6); cp(d, q, k, j); OM(d->m_0, k); OM(d->m_6, j); }
// as ._Z10f_00aa733cP11Rs_00aa733cS0_ 00aa733c
