#include "wkc2.h"
struct P_00a54274 { u32 z[4]; u32 m_16, m_20; u32 m_24, m_28; u32 y[6]; const void* m_56; u32 m_60; u8 m_64, m_65; u32 x[13]; void* m_120; };
struct R_00a54274 { char z[64]; u8 m_64; u32 m_68, m_72, m_76, m_80, m_84, m_88; };
extern int g_0141b690_[]; extern u32 g_0143156c_[];
extern "C" { void fn_00a40114(void*, u8); int fn_00a401b4(void*, u16); void fn_00a402a4(void*, u32); u32 fn_00a2e494(); static u32 __attribute__((noinline)) stub_00a52c10(void*, void*, u16, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32);
u32 fn_00a5e5f8(int); void fn_00a5ec70(R_00a54274*, u32); int fn_00a5e79c(R_00a54274*, P_00a54274*); char* fn_00bcdd30(const char*, int); void* fn_00ac8bac(char*);
int fn_00a971cc(int, int, void*); int fn_00a7e87c(void*); int fn_00a7eab8(void*, void*, void*); int fn_00aa5d44(u32, const char*, int, const char*, ...); }
u32 f_00a54274(P_00a54274* p) { char* b = (char*)__builtin_alloca(6); fn_00a401b4(b, 1); fn_00a401b4(b + 2, 112); fn_00a401b4(b + 4, 0); return stub_00a52c10(p->m_120, b, 6, 36); }
// as ._Z10f_00a54274P10P_00a54274 00a54274
