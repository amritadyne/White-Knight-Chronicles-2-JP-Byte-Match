#include "wkc2.h"
struct Dv { char z[92]; char* m_92; char* m_96; char* m_100; };
extern "C" { void fn_00b79c10(Dv*, u32, u32); void fn_00b82fa0(char*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; };
struct Rw { char z[1004]; u32 v; };
static inline u32 gt(const Rn* t, u32 i) { return t->m_1004[t->m_1000][i]; }
static inline u32 gd(const Rn* t, int d, u32 i) { return t->m_1004[d][i]; }
static inline u32 g3(const u32* p, u32 i) { return p[i]; }
static inline u32 g4(const Rn* t, u32 i) { return *(&t->m_1004[0][0] + i); }
struct Sx { int d; u32 v[256]; }; static inline u32 g5(const int* p, u32 i) { return ((Sx*)p)->v[i]; }
struct Nx { char z[996]; u32 v; };
void f(Rn* t) { if (--t->m_1000 < 0) fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PopRenderState error : "), "stack under flow")); Dv* v = t->m_4;  for (u64 i = 0; i < 32; i++) fn_00b79c10(v, i, ((Rn*)((u32*)t + (t->m_1000 * 32 + (u32)i)))->m_1004[0][0]); fn_00b82fa0(v->m_100 + 24); }
// as ._Z1fP2Rn 00b59ccc
