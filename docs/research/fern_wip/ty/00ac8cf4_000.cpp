// flags: -O2
#include "wkc2.h"
struct P { u32 z[4]; u32 m_16, m_20; u32 m_24, m_28; u32 y[6]; const void* m_56; u32 m_60; u8 m_64, m_65; u32 x[13]; void* m_120; };
struct R { char z[64]; u8 m_64; u32 m_68, m_72, m_76, m_80, m_84, m_88; };
extern int g_0141b690_[]; extern u32 g_0143156c_[];
extern "C" { void fn_00a40114(void*, u8); void fn_00a401b4(void*, u16); void fn_00a402a4(void*, u32); u32 fn_00a2e494(); u32 fn_00a52c10(void*, void*, u16, int); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32);
u32 fn_00a5e5f8(int); void fn_00a5ec70(R*, u32); int fn_00a5e79c(R*, P*); char* fn_00bcdd30(const char*, int); void* fn_00ac8bac(char*);
int fn_00a971cc(int, int, void*); int fn_00a7e87c(void*); int fn_00a7eab8(void*, void*, void*); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
void* f(const char* a, char** o, int c) { unsigned long long h__ = (u32)a; char* e = fn_00bcdd30((char*)a, c); if (e == 0) return 0; int n = e - (char*)a; if (o) *o = e + 1; char* b = (char*)__builtin_alloca(n + 1); fn_00bc8580(b, (void*)((const char*)(u32)h__), n); b[n] = 0; return fn_00ac8bac(b); }
// as ._Z1fPKcPPci 00ac8cf4
