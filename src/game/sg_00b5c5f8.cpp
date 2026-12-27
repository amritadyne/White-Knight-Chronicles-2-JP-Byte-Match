#include "wkc2.h"
struct Li_00b5c5f8 { u32 m_0, m_4, m_8; };
struct Tm_00b5c5f8 { char z[16]; u32 m_16; char y[34]; u16 m_54; char x[4]; u32 m_60; };
struct Sg_00b5c5f8 { u16 id; char z[18]; };
struct Ms_00b5c5f8 { char z[16]; u32 m_16; char y[36]; u32 m_56; };
struct Dc_00b5c5f8 { char z[20]; u16 m_20; u16 m_22; char y[8]; };
struct Ei_00b5c5f8 { u32 o; u32 z; }; struct At_00b5c5f8 { u16 k, v; };
static inline char* f1(const Tm_00b5c5f8* t, u32 i) { u32 a = (u32)t + i; return (char*)(a + t->m_16); }
static inline char* f2(const Tm_00b5c5f8* t, u32 i) { u32 a = i + (u32)t; return (char*)(a + t->m_16); }
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const Tm_00b5c5f8* t, const u32& i) { return (char*)t + i + t->m_16; }
static inline char* f5(const Tm_00b5c5f8* t, u32 i) { char* a = (char*)t; a += i; a += t->m_16; return a; }
static inline char* f6(const Tm_00b5c5f8* t, u32 i) { u32 a = (u32)t; a += i; a += t->m_16; return (char*)a; }
static inline char* f7(const Tm_00b5c5f8* t, int i) { return (char*)t + i + t->m_16; }
static inline char* f8(const Tm_00b5c5f8* t, Li_00b5c5f8* l) { return (char*)t + l->m_8 + t->m_16; }
static inline char* f9(Li_00b5c5f8* l, const Tm_00b5c5f8* t) { char* a = (char*)t + l->m_8; return a + t->m_16; }
static inline char* fa(const void* t, u32 i) { return (char*)t + i; }
static inline void bt(u32& m, u32 k) { switch (k) { case 11: m |= 8; break; case 5: m |= 1; break; case 7: m |= 2; break; case 9: m |= 4; break; } }
static inline char* el(const Tm_00b5c5f8* t, u32 i) { return (char*)t + i + t->m_16; }
u32 f_00b5c5f8(Ms_00b5c5f8* e) { Dc_00b5c5f8* d = (Dc_00b5c5f8*)((char*)e + e->m_16 + e->m_56); u32 n = d->m_20; char* a0 = (char*)d + 32; At_00b5c5f8* a = (At_00b5c5f8*)(a0 + d->m_22 * 16); u32 m = 0; u32 j = n; while (j--) { bt(m, a->k); a++; } return m; }
// as ._Z10f_00b5c5f8P11Ms_00b5c5f8 00b5c5f8
