#include "wkc2.h"
struct Dv;
extern "C" { void fn_00b78810(Dv*, u32, u32*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); Os* fn_00c6d290(Os*, u32); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; };
static inline u32* a1(u32* p, u32 i) { return p + i; }
static inline u32* a2(Rn* t, int d, u32 i) { return &t->m_1004[d][i]; }
struct Rq : Rn { u32* at(int d, u32 i) { return &m_1004[d][i]; } u32* a0(u32 i) { return &m_1004[m_1000][i]; } void sv(u32 i) { fn_00b78810(m_4, i, &m_1004[m_1000][i]); } };
struct S1 { u32 v[32]; }; struct Rs { u32 m_0; Dv* m_4; char z[992]; int m_1000; S1 s[8]; };
static inline void sv(Dv* d, u32 i, u32* o) { fn_00b78810(d, i, o); }
static inline void sr(Dv* d, u32 i, u32& o) { fn_00b78810(d, i, &o); }
extern const char lbl_0120c1e8[];
void f(Rn* t) { Dv* d = t->m_4; for (u64 i = 0; i < 32; i++) fn_00b78810(d, (u32)i, (u32*)((char*)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)); if (++t->m_1000 > 16) fn_00c6b7a8(fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PushRenderState error: "), "stack over flow = "), "stack size("), 16), lbl_0120c1e8)); }
// as ._Z1fP2Rn 00b59db8
