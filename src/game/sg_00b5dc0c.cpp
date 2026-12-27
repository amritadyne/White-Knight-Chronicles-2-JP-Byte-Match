#include "wkc2.h"
struct Li_00b5dc0c { u32 m_0, m_4, m_8; };
struct Tm_00b5dc0c { char z[16]; u32 m_16; char y[34]; u16 m_54; char x[4]; u32 m_60; };
struct Sg_00b5dc0c { u16 id; char z[18]; };
struct Ms_00b5dc0c { char z[16]; u32 m_16; char y[36]; u32 m_56; };
struct Dc_00b5dc0c { char z[20]; u16 m_20; u16 m_22; char y[8]; };
struct Ei_00b5dc0c { u32 o; u32 z; }; struct At_00b5dc0c { u16 k, v; };
static inline char* f1(const Tm_00b5dc0c* t, u32 i) { u32 a = (u32)t + i; return (char*)(a + t->m_16); }
static inline char* f2(const Tm_00b5dc0c* t, u32 i) { u32 a = i + (u32)t; return (char*)(a + t->m_16); }
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const Tm_00b5dc0c* t, const u32& i) { return (char*)t + i + t->m_16; }
static inline char* f5(const Tm_00b5dc0c* t, u32 i) { char* a = (char*)t; a += i; a += t->m_16; return a; }
static inline char* f6(const Tm_00b5dc0c* t, u32 i) { u32 a = (u32)t; a += i; a += t->m_16; return (char*)a; }
static inline char* f7(const Tm_00b5dc0c* t, int i) { return (char*)t + i + t->m_16; }
static inline char* f8(const Tm_00b5dc0c* t, Li_00b5dc0c* l) { return (char*)t + l->m_8 + t->m_16; }
static inline char* f9(Li_00b5dc0c* l, const Tm_00b5dc0c* t) { char* a = (char*)t + l->m_8; return a + t->m_16; }
static inline char* fa(const void* t, u32 i) { return (char*)t + i; }
static inline void bt(u32& m, u32 k) { if ((u16)(k - 13) <= 10) m |= 1 << (u16)k - 13; }
static inline char* el(const Tm_00b5dc0c* t, u32 i) { return (char*)t + i + t->m_16; }
u32 f_00b5dc0c(Tm_00b5dc0c* t, Li_00b5dc0c* l) { Sg_00b5dc0c* s = (Sg_00b5dc0c*)f3(t, l->m_8, t->m_16); u32 r = 0; for (s8 i = 0; i < l->m_4; i++, s++) { Ms_00b5dc0c* e = s->id < t->m_54 ? (Ms_00b5dc0c*)el(t, ((Ei_00b5dc0c*)el(t, t->m_60))[s->id].o) : 0; Dc_00b5dc0c* d = (Dc_00b5dc0c*)((char*)e + e->m_56 + e->m_16); r |= *(u32*)((char*)d + 16); } return r; }
// as ._Z10f_00b5dc0cP11Tm_00b5dc0cP11Li_00b5dc0c 00b5dc0c
