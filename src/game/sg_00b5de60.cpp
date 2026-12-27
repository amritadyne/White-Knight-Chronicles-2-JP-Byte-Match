#include "wkc2.h"
struct Li_00b5de60 { u32 m_0, m_4, m_8; };
struct Tm_00b5de60 { char z[16]; u32 m_16; char y[34]; u16 m_54; char x[4]; u32 m_60; };
struct Sg_00b5de60 { u16 id; char z[18]; };
struct Ms_00b5de60 { char z[16]; u32 m_16; char y[36]; u32 m_56; };
struct Dc_00b5de60 { char z[20]; u16 m_20; u16 m_22; char y[8]; };
struct Ei_00b5de60 { u32 o; u32 z; }; struct At_00b5de60 { u16 k, v; };
static inline char* f1(const Tm_00b5de60* t, u32 i) { u32 a = (u32)t + i; return (char*)(a + t->m_16); }
static inline char* f2(const Tm_00b5de60* t, u32 i) { u32 a = i + (u32)t; return (char*)(a + t->m_16); }
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const Tm_00b5de60* t, const u32& i) { return (char*)t + i + t->m_16; }
static inline char* f5(const Tm_00b5de60* t, u32 i) { char* a = (char*)t; a += i; a += t->m_16; return a; }
static inline char* f6(const Tm_00b5de60* t, u32 i) { u32 a = (u32)t; a += i; a += t->m_16; return (char*)a; }
static inline char* f7(const Tm_00b5de60* t, int i) { return (char*)t + i + t->m_16; }
static inline char* f8(const Tm_00b5de60* t, Li_00b5de60* l) { return (char*)t + l->m_8 + t->m_16; }
static inline char* f9(Li_00b5de60* l, const Tm_00b5de60* t) { char* a = (char*)t + l->m_8; return a + t->m_16; }
static inline char* fa(const void* t, u32 i) { return (char*)t + i; }
static inline void bt(u32& m, u32 k) { if ((u16)(k - 13) <= 10) m |= 1 << (u16)k - 13; }
static inline char* el(const Tm_00b5de60* t, u32 i) { return (char*)t + i + t->m_16; }
u32 f_00b5de60(Tm_00b5de60* t, Li_00b5de60* l) { u32 r = 0; u32 c = l->m_4; Sg_00b5de60* s = (Sg_00b5de60*)f3(t, l->m_8, t->m_16); for (u32 i = 0; i != c; i++, s++) { Ms_00b5de60* e = s->id < t->m_54 ? (Ms_00b5de60*)el(t, ((Ei_00b5de60*)el(t, t->m_60))[s->id].o) : 0; Dc_00b5de60* d = (Dc_00b5de60*)((char*)e + e->m_16 + e->m_56); u16 n = d->m_20; char* a0 = (char*)d + 32; At_00b5de60* a = (At_00b5de60*)(a0 + d->m_22 * 16); u32 m = 0; for (u32 j = 0; j < n; j++, a++) { bt(m, a->k); } r |= m; } return r; }
// as ._Z10f_00b5de60P11Tm_00b5de60P11Li_00b5de60 00b5de60
