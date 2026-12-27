#include "wkc2.h"
struct P_00a5caa8 { u32 m_0; u32 z[2]; u32 m_12, m_16, m_20; u32 y[11]; u32 m_68, m_72; u32 x[4]; void* m_92; };
struct T1_00a5caa8 { u32 a; void (*m_4)(void*, u32); u32 b[5]; u32 (*m_28)(u32); }; struct T2_00a5caa8 { u32 a[10]; u64 (*m_40)(u32); };
extern const T1_00a5caa8 g_013544c4_; extern const T2_00a5caa8 g_01354468_;
struct S1_00a5caa8 { void* a; u16 m_4; u32 m_8; u8 m_12; }; struct S2_00a5caa8 { u32 a; u32 m_4, m_8, m_12; u16 m_16; u8 m_18; };
struct V_00a5caa8 { float x, y, z, w; void operator=(const V_00a5caa8& o) { x = o.x; y = o.y; z = o.z; w = o.w; } };
struct Sn_00a5caa8 { char z[112]; int m_112; }; struct Q_00a5caa8 { char z0[24]; const char* m_24; char z1[92]; char m_120[4]; };
struct Gc_00a5caa8 { u32 z[2]; int m_8; u32 z2[13]; int m_64, m_68; }; extern Gc_00a5caa8 g_01538a80_;
struct Pr_00a5caa8 { u32 a, b; }; struct S3_00a5caa8 { char n[256]; Pr_00a5caa8 p; void (*cb)(); }; extern int g_0141abd0_; extern char g_01531688_[];
extern "C" { int fn_00a5dabc(void*, S1_00a5caa8*); int fn_00a5dc98(void*, S2_00a5caa8*); static int __attribute__((noinline)) stub_00a5c228(P_00a5caa8*, void*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00a81860(void*, V_00a5caa8*, V_00a5caa8*, V_00a5caa8*); void fn_00a96130(void*); int fn_00a93740(Sn_00a5caa8**); int fn_00a9614c(void*, Sn_00a5caa8*, const char*);
u32 fn_00a3cf5c(Pr_00a5caa8*, u32, u32*); u32 fn_00a2e6f8(u32); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8af0(void*, const void*, u32); u32 fn_00a3e2c0(S3_00a5caa8*); void fn_00a3232c(); }
int f_00a5caa8(P_00a5caa8* p, u8 c) { S1_00a5caa8 s; if (p->m_92 == 0) return -11; void* b = __builtin_alloca(g_013544c4_.m_28(16)); g_013544c4_.m_4(b, g_013544c4_.m_28(16)); s.m_4 = p->m_0; s.m_8 = p->m_12; s.m_12 = c; u64 q = g_01354468_.m_40(p->m_68); s.a = (void*)q; if (q == 0) return -21; int r = fn_00a5dabc(b, &s); if (0 != r) return r; return stub_00a5c228(p, b, 4, 33); }
// as ._Z10f_00a5caa8P10P_00a5caa8h 00a5caa8
