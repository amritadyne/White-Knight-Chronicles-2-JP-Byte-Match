#include "wkc2.h"
struct Li { u32 m_0, m_4, m_8; };
struct Tm { char z[16]; u32 m_16; char y[34]; u16 m_54; char x[4]; u32 m_60; };
struct Sg { u16 id; char z[18]; };
struct Ms { char z[16]; u32 m_16; char y[36]; u32 m_56; };
struct Dc { char z[20]; u16 m_20; u16 m_22; char y[8]; };
struct Ei { u32 o; u32 z; }; struct At { u16 k, v; };
static inline char* f1(const Tm* t, u32 i) { u32 a = (u32)t + i; return (char*)(a + t->m_16); }
static inline char* f2(const Tm* t, u32 i) { u32 a = i + (u32)t; return (char*)(a + t->m_16); }
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const Tm* t, const u32& i) { return (char*)t + i + t->m_16; }
static inline char* f5(const Tm* t, u32 i) { char* a = (char*)t; a += i; a += t->m_16; return a; }
static inline char* f6(const Tm* t, u32 i) { u32 a = (u32)t; a += i; a += t->m_16; return (char*)a; }
static inline char* f7(const Tm* t, int i) { return (char*)t + i + t->m_16; }
static inline char* f8(const Tm* t, Li* l) { return (char*)t + l->m_8 + t->m_16; }
static inline char* f9(Li* l, const Tm* t) { char* a = (char*)t + l->m_8; return a + t->m_16; }
static inline char* fa(const void* t, u32 i) { return (char*)t + i; }
static inline void bt(u32& m, u32 k) { switch (k) { case 11: m |= 8; break; case 5: m |= 1; break; case 7: m |= 2; break; case 9: m |= 4; break; } }
static inline char* el(const Tm* t, u32 i) { return (char*)t + i + t->m_16; }
u32 f(Tm* t, Li* l) { u32 r = 0; u32 c = l->m_4; Sg* s = (Sg*)f3(t, l->m_8, t->m_16); for (u32 i = 0; i != c; i++, s++) { Ms* e = s->id < t->m_54 ? (Ms*)el(t, ((Ei*)el(t, t->m_60))[s->id].o) : 0; Dc* d = (Dc*)((char*)e + e->m_16 + e->m_56); u32 n = d->m_20; char* a0 = (char*)d + 32; At* a = (At*)(a0 + d->m_22 * 16); u32 m = 0; for (u32 j = n; j != 0; j--) { bt(m, a->k); a++; } r |= m; } return r; }
// as ._Z1fP2TmP2Li 00b5dd18
