#include "wkc2.h"
struct P_00a31fb8 { u32 m_0; u32 z[2]; u32 m_12, m_16, m_20; u32 y[11]; u32 m_68, m_72; u32 x[4]; u32 m_92; };
struct T1_00a31fb8 { u32 a; void (*m_4)(void*, u32); u32 b[5]; u32 (*m_28)(u32); }; struct T2_00a31fb8 { u32 a[10]; void* (*m_40)(u32); };
extern const T1_00a31fb8 g_013544c4_; extern const T2_00a31fb8 g_01354468_;
struct S1_00a31fb8 { void* a; u16 m_4; u32 m_8; u8 m_12; }; struct S2_00a31fb8 { void* a; u32 m_4, m_8, m_12; u16 m_16; u8 m_18; };
struct V_00a31fb8 { float v[4]; void operator=(const V_00a31fb8& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; } };
struct Sn_00a31fb8 { char z[112]; int m_112; }; struct Q_00a31fb8 { char z0[24]; const char* m_24; char z1[92]; char m_120[4]; };
struct Gc_00a31fb8 { u32 z[2]; int m_8; u32 z2[13]; int m_64, m_68; }; Gc_00a31fb8 g_01538a80_;
struct Pr_00a31fb8 { u32 a, b; }; struct S3_00a31fb8 { char n[256]; Pr_00a31fb8 p; void (*cb)(); }; extern int g_0141abd0_; struct Gm_00a31fb8 { char z[1408]; char m_1408[256]; }; Gm_00a31fb8 g_01531688_;
extern "C" { int fn_00a5dabc(void*, S1_00a31fb8*); int fn_00a5dc98(void*, S2_00a31fb8*); int fn_00a5c228(P_00a31fb8*, void*, int, int); void fn_00a81860(void*, V_00a31fb8*, V_00a31fb8*, V_00a31fb8*); void fn_00a96130(void*); int fn_00a93740(Sn_00a31fb8**); int fn_00a9614c(void*, Sn_00a31fb8*, const char*);
u32 fn_00a3cf5c(Pr_00a31fb8*, u32, u32*); static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8af0(void*, const void*, u32); u32 fn_00a3e2c0(S3_00a31fb8*); void fn_00a3232c(); }
u32 f_00a31fb8(u32 n) { u32 c = 0; g_0141abd0_ = -1; Pr_00a31fb8* b = (Pr_00a31fb8*)__builtin_alloca((n + 1) * 8); u32 r = stub_00a2e6f8(fn_00a3cf5c(b, n + 1, &c)); if (r != 0) return r; if (c != 0 && n < c) { S3_00a31fb8 s; fn_00bc80a0(&s, 0, 268); fn_00bc8af0(&s, g_01531688_.m_1408, 256); __builtin_memcpy(&s.p, &b[n], 8); s.cb = fn_00a3232c; r = fn_00a3e2c0(&s); if (r == 0) g_0141abd0_ = n; return stub_00a2e6f8(r); } return 3500; }
// as ._Z10f_00a31fb8j 00a31fb8
