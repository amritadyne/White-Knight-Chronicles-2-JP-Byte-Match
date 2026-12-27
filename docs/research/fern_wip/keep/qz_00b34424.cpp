#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in the original
inline void* operator new(unsigned long, void* p) { return p; }
struct Cx { u32 *m_0, *m_4, *m_8; }; extern "C" { void fn_00b33864(void*, u8); void fn_00bcdf50(Cx*, u32); int fn_00b34268(void*, u32*, u32*); void fn_01058cc8(void*, u32*); u32 fn_00bcdf60(); void fn_00ae33f8(Cx*); void fn_00ae3564(Cx*, u32); extern Cx* g_015502b0; }
static inline void ck(Cx* c, u32 n) { if ((u32)c->m_4 - (u32)c->m_8 < n) fn_00bcdf50(c, n >> 2); }
struct Rn { u32 m_0; u32 m_4, m_8, m_12; void in(u32 v, u32 p, u32 n) { m_4 = p; m_8 = n; m_0 = v; m_12 = 0; } };
struct Lk { u32 z[6]; u32 m_24, m_28, m_32; void in() { m_28 = (u32)this; m_24 = 0; m_32 = 0; } };
struct Nd { ua m_0, m_4, m_8, m_12, m_16, m_20; u8 m_24; u32 m_28[6]; u32 m_52; ua m_56; ua m_60; u32 m_64, m_68; u8 m_72; u32 m_76; bool m_80; u32 y[3]; char m_96[4]; Nd(u32 v, u32 p, u32 n, u8 k) : m_0(v), m_4(p), m_8(n), m_12(0), m_16(n), m_20(0), m_24(false), m_52(0), m_56((u32)m_28), m_60(0), m_72(k), m_76(0), m_80(false) { } };
struct T { char z[1448]; u32 al[26]; Nd* m_1552; void* m_1556; };
Nd* f(T* t, u8 k) { if (t->m_1556) { fn_00b33864(t->al, 0); t->m_1556 = 0; } u32 n, v; int a = fn_00b34268(t->al, &n, &v); n -= 96; Nd* d = new ((void*)a) Nd(v, a + 96, n, k); if ((u32)g_015502b0->m_4 - (u32)g_015502b0->m_8 < 128) fn_00bcdf50(g_015502b0, 32); u32 o; u32 l = fn_00bcdf60(); d->m_68 = l; fn_01058cc8((void*)l, &o); fn_00ae3564(g_015502b0, o); fn_01058cc8((void*)fn_00bcdf60(), &d->m_64); __asm__ volatile ("lwsync" : : : "memory"); fn_00ae33f8(g_015502b0); t->m_1552 = d; return d; }
// as ._Z1fP1Th 00b34424
