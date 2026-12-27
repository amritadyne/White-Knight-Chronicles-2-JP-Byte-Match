#include "wkc2.h"
struct Rg_00a9db64 { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };
#define GM(t,k) ((((u16*)t)[k/2+1] << 16) | (((u64)((u16*)t)[k/2+2] << 32) | (((u16*)t)[k/2])))
#define OM(t,k,m) { u16* p = (u16*)t; s64 z = ((((p[k/2+1] << 16) | ((u64)p[k/2+2] << 32)) | (p[k/2])) | (m)); p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32; }
static inline void st(Rg_00a9db64* t, int n, int x) { if (((s64)GM(t, 6) >> n & 1) && ((s16*)t)[n] == x) return; ((s16*)t)[n] = x; OM(t, 0, (u64)1 << n); OM(t, 6, (u64)1 << n); }
struct Pt_00a9db64 { int a, b; }; struct Gg_00a9db64 { int z[11]; int m_44; Pt_00a9db64 m_48[81]; int m_696; }; extern Gg_00a9db64 g_01538b14_; struct Vo_00a9db64 { char z[17]; s8 m_17; char y[14]; s16 m_32, y2, m_36, y3, m_40, m_42; char x[16]; Rg_00a9db64 m_60; };
extern "C" void fn_00aa6e64(Rg_00a9db64*, int, int);
void f_00a9db64(Vo_00a9db64* v, int k) { int x = (((v->m_36 * g_01538b14_.m_44 >> 12) * g_01538b14_.m_48[v->m_32].b >> 12) * (v->m_42 * v->m_40 >> 7)) >> 12; if (g_01538b14_.m_696) x = v->m_17 >= 0 ? x : 0; if (k) fn_00aa6e64(&v->m_60, 8, x); else st(&v->m_60, 8, x); }
// as ._Z10f_00a9db64P11Vo_00a9db64i 00a9db64
