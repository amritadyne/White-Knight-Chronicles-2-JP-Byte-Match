from hv1 import *; from hpre import H
A=H()
go('00e88f80',A+'''typedef vector unsigned short V8;
struct Ix { int a, b, c; };
void f_(void* q, V8* p, int n, u16 v, const int* ix) { union { V8 q; u16 u[8]; } a, b; a.u[4] = a.u[5] = ix[0] - 1; a.u[0] = ix[1] - 1; a.u[2] = ix[1] - 1; a.u[1] = ix[2] - 1; a.u[3] = ix[2] - 1; b.u[0] = b.u[1] = b.u[2] = b.u[3] = b.u[4] = b.u[5] = v; b.u[6] = b.u[7] = 0;
 V8* const e = p + n; const V8 k = b.q, l = a.q; while (p < e) { *p = vec_add(*p, vec_and((V8)vec_cmpgt(*p, l), k)); p++; } }
// as ._Z2f_PvPU8__vectortitPKi 00e88f80
''',[],sh=0)
go('00d93b88',A+'''struct T4 { int a, b, c, d; }; extern T4 tab[]; extern float ftb[];
struct Cy { char p[32]; hkV m_32[3]; hkV m_80; void f(const u16* ix, int n, hkV* o) const; };
void Cy::f(const u16* ix, int n, hkV* o) const { for (int i = 0; i < n; i++) { o->q = m_32[tab[ix[0]].a].q; union { float f[4]; V4 q; } s; s.f[0] = ftb[ix[0]]; o->q = vec_madd(m_80.q, vec_splat(s.q, 0), vec_sld(o->q, o->q, 0)); union { u32 u[4]; V4 q; } w; w.q = o->q; w.u[3] = ix[0] | 0x3f000000; o->q = w.q; ix++; o++; } }
// as ._ZNK2Cy1fEPKtiP3hkV 00d93b88
''',[],sh=0)
go('00d7cc68',A+'''typedef void Fn(); extern "C" Fn f0, f1, f2, f3, f4, f5, f6, f7, f8, f9;
struct Rg { Fn *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36, *m_40, *m_44; bool m_48, m_49, m_50; };
struct Di { int rg(const Rg& r, int a, int b) __asm__("fn_00d7ad00"); };
int f_(Di* d) { Rg r; r.m_16 = f0; r.m_20 = f1; r.m_12 = f2; r.m_0 = f3; r.m_44 = f4; r.m_4 = f5; r.m_24 = f6; r.m_28 = f7; r.m_32 = f8; r.m_36 = f9; r.m_8 = 0; r.m_40 = 0; r.m_48 = true; r.m_49 = false; r.m_50 = false; return d->rg(r, -1, -1); }
// as ._Z2f_P2Di 00d7cc68
''',[],sh=0)
go('00fffae8',A+'''struct Cm { u8 t; char p[3]; int b; float m_8; int c; V4 m_16, m_32, m_48, m_64, m_80, m_96, m_112; }; struct Si { V4 m_0, m_16; };
void f_(const Si* s, Cm* p, u64 e) { const u64 end = e ? e : ~0ull; while ((u64)(u32)p < end) { switch (p->t) { case 0: { union { float f[4]; V4 q; } m; m.f[0] = p->m_8; const V4 z = {0,0,0,0}; p->m_16 = vec_madd(s->m_16, vec_splat(m.q, 0), p->m_16); p->m_64 = z; p->m_80 = z; p++; break; } case 1: case 2: { const V4 z = {0,0,0,0}; p->m_64 = z; p->m_80 = z; p++; break; } case 3: return; default: __asm__ volatile ("tw 31,1,1"); } } }
// as ._Z2f_PK2SiP2Cmy 00fffae8
''',[],sh=0)
