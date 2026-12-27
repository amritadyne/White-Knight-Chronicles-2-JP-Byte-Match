#include "wkc2.h"
struct Tm { char z[16]; volatile u32 m_16; char y[30]; u16 m_50; char x[12]; volatile u32 m_64; volatile u32 m_68; volatile u32 m_72; };
extern "C" void fn_00bc8580(void*, const void*, u32);
struct M3 { float f[12]; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline char* f6(u32 t, u32 i, u32 b) { return (char*)(t + i + b); }
static inline u32 mn(u32 a, u32 b) { return a < b ? a : b; }
static inline u32 mx(u32 a, u32 b) { return a > b ? b : a; }
static inline const u32& mr(const u32& a, const u32& b) { return b < a ? b : a; }
static inline M3* e1(const Tm* t) { return (M3*)f3(t, t->m_72, t->m_16); }
static inline M3* e2(const Tm* t) { const Tm* q = t; return (M3*)f3(q, t->m_72, t->m_16); }
static inline M3* e3(const Tm* t) { u32 b = (u32)t; return (M3*)(b + t->m_72 + t->m_16); }
static inline void c1(M3* o, const M3* s, u32 n) { fn_00bc8580(o, s, n * sizeof(M3)); }
static inline void c2(void* o, const void* s, int n) { fn_00bc8580(o, s, n * 48); }
static inline void c3(void* o, const void* s, u32 n) { fn_00bc8580(o, s, (n * 48) & ~15); }
static inline void c4(void* o, const void* s, u32 n) { fn_00bc8580(o, s, n & ~15); }
void f(const Tm* t, void* o, u32 m) { u32 n = t->m_50; if (n > m) n = m; fn_00bc8580(o, f3(t, t->m_72, t->m_16), (n * 48) & ~15); }
// as ._Z1fPK2TmPvj 00b60c30
