#include "wkc2.h"
struct Cu_00b41084 { u32 z[2]; u32* m_8; }; struct Cx_00b41084 { char z[592]; u32 a[16]; u32 c[16]; char y[11216]; u32 m_11936; };
struct Cy_00b41084 { char z[592]; int a[16]; int c[16]; char y[11216]; u32 m_11936; };
static inline void pv(Cu_00b41084* k, u32 r, u32 v) { u32* p = k->m_8; p[0] = r | 0x40000; p[1] = v; k->m_8 = p + 2; }
static inline void px(Cu_00b41084* k, u32 r, u32 v) { u32* p = k->m_8; p[0] = r | 0x40000; p[1] = v; k->m_8 += 2; }
static inline u32 ga(const Cx_00b41084* t, u32 i) { return t->a[i]; }
static inline u32 gb(u32 i, const Cx_00b41084* t) { return t->a[i]; }
static inline u32* gc(u32 i, Cx_00b41084* t) { return (u32*)&t->c[i]; }
void f_00b41084(Cx_00b41084* t, Cu_00b41084* k) { u32 m = t->m_11936; for (int i = 0; i < 16; i++, m >>= 1) { if (!ga(t, i) || !(m & 1)) { if (!t->c[i]) { t->c[i] = 1; px(k, 5952 + i * 4, 2); px(k, 5760 + i * 4, 0); } } } }
// as ._Z10f_00b41084P11Cx_00b41084P11Cu_00b41084 00b41084
