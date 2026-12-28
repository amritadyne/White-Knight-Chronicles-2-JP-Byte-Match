#include "wkc2.h"
struct P_00a5c38c { u32 m_0; u32 z[2]; u32 m_12, m_16, m_20; u32 y[11]; u32 m_68, m_72; u32 x[4]; void* m_92; };
struct T1_00a5c38c { u32 a; void (*m_4)(void*, u32); u32 b[5]; u32 (*m_28)(u32); }; struct T2_00a5c38c { u32 a[10]; long long (*m_40)(u32); };
extern const T1_00a5c38c g_013544c4_; extern const T2_00a5c38c g_01354468_;
struct S1_00a5c38c { void* a; u16 m_4; u32 m_8; u8 m_12; }; struct S2_00a5c38c { void* a; u32 m_4, m_8, m_12; u16 m_16; u8 m_18; };
struct V_00a5c38c { float x, y, z, w; void operator=(const V_00a5c38c& o) { x = o.x; y = o.y; z = o.z; w = o.w; } };
struct Sn_00a5c38c { char z[112]; int m_112; }; struct Q_00a5c38c { char z0[24]; const char* m_24; char z1[92]; char m_120[4]; };
struct Gc_00a5c38c { u32 z[2]; int m_8; u32 z2[13]; int m_64, m_68; }; extern Gc_00a5c38c g_01538a80_;
struct Pr_00a5c38c { u32 a, b; }; struct S3_00a5c38c { char n[256]; Pr_00a5c38c p; void (*cb)(); }; extern int g_0141abd0_; extern char g_01531688_[];
extern "C" { int fn_00a5dabc(void*, S1_00a5c38c*); int fn_00a5dc98(void*, S2_00a5c38c*); static int __attribute__((noinline)) stub_00a5c228(P_00a5c38c*, void*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00a81860(void*, V_00a5c38c*, V_00a5c38c*, V_00a5c38c*); void fn_00a96130(void*); int fn_00a93740(Sn_00a5c38c**); int fn_00a9614c(void*, Sn_00a5c38c*, const char*);
u32 fn_00a3cf5c(Pr_00a5c38c*, u32, u32*); u32 fn_00a2e6f8(long); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8af0(void*, const void*, u32); u32 fn_00a3e2c0(S3_00a5c38c*); void fn_00a3232c(); }
int f_00a5c38c(P_00a5c38c* p) { S2_00a5c38c s; void* b = __builtin_alloca(g_013544c4_.m_28(20)); g_013544c4_.m_4(b, g_013544c4_.m_28(20)); s.m_16 = p->m_0; s.m_12 = p->m_20; s.m_18 = p->m_72 >> 28; long long k = g_01354468_.m_40(p->m_68); long h__ = (long)k; s.m_8 = p->m_16; s.a = ((void*)h__); s.m_4 = p->m_12; if (k == 0) return -21; int r = fn_00a5dc98(b, &s); if (r != 0) return r; return stub_00a5c228(p, b, 4, 32); }
// as ._Z10f_00a5c38cP10P_00a5c38c 00a5c38c
