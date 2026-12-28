#include "wkc2.h"
struct P { u32 z[4]; u32 m_16, m_20; u32 m_24, m_28; u32 y[6]; const void* m_56; u32 m_60; u8 m_64, m_65; u32 x[13]; void* m_120; };
struct R { char z[64]; u8 m_64; u32 m_68, m_72, m_76, m_80, m_84, m_88; };
extern int g_0141b690_[]; extern u32 g_0143156c_[];
extern "C" { void fn_00a40114(void*, u8); void fn_00a401b4(void*, u16); void fn_00a402a4(void*, u32); u32 fn_00a2e494(); u32 fn_00a52c10(void*, void*, u16, int); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32);
u32 fn_00a5e5f8(int); void fn_00a5ec70(R*, u32); int fn_00a5e79c(R*, P*); char* fn_00bcdd30(const char*, int); void* fn_00ac8bac(char*);
int fn_00a971cc(int, int, void*); int fn_00a7e87c(void*); int fn_00a7eab8(void*, void*, void*); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
int f(P* p, int i, u32 c, u32 d) { if (p == 0 || i >= 0) return -21; u32 n = fn_00a5e5f8(0); R* b = (R*)__builtin_alloca(n); fn_00a5ec70(b, n); b->m_68 = p->m_16; b->m_72 = p->m_20; b->m_84 = c; b->m_76 = i; b->m_80 = i; b->m_88 = d; b->m_64 = 4; return fn_00a5e79c(b, p); }
// as ._Z1fP1Pijj 00a5e978
