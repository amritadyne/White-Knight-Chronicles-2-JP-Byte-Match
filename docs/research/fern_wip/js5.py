from hv1 import *; from hpre import H; from oclimb import *
A=H(); w=sys.argv[1]
if w=='a':
  pre=A+'''typedef void Fn(); extern "C" Fn f0, f1, f2, f3, f4, f5, f6, f7, f8, f9;
struct Rg { Fn *m_0, *m_4, *m_8, *m_12, *m_16, *m_20, *m_24, *m_28, *m_32, *m_36, *m_40, *m_44; hkBool m_48, m_49, m_50; };
struct Di { int rg(const Rg& r, int a, int b) __asm__("fn_00d7ad00"); };
int f_(Di* d) { Rg r; '''
  st='r.m_16 = f0; r.m_20 = f1; r.m_12 = f2; r.m_0 = f3; r.m_44 = f4; r.m_4 = f5; r.m_24 = f6; r.m_28 = f7; r.m_32 = f8; r.m_36 = f9; r.m_8 = 0; r.m_40 = 0; r.m_48 = true; r.m_49 = false; r.m_50 = false;'.replace('; ',';|').split('|')
  init('00d7cc68',pre+'} // as ._Z2f_P2Di 00d7cc68\n')
  r=climb(lambda q:pre+' '.join(q)+' return d->rg(r, -1, -1); }\n// as ._Z2f_P2Di 00d7cc68\n',st,90,1,'hp/js5a'); raw(r,n=0,m=40)
if w=='b':
  T='''typedef vector unsigned short V8;
void f_(void* q, V8* p, int n, u16 v, const int* ix) { V8 a, b; ST
 V8* const e = p + n; while (p < e) { *p = vec_add(*p, vec_and((V8)vec_cmpgt(*p, a), b)); p++; } }
// as ._Z2f_PvPU8__vectortitPKi 00e88f80
'''
  L=['u16* const w = (u16*)&a; w[5] = w[4] = ix[0] - 1; w[0] = ix[1] - 1; w[2] = ix[1] - 1; w[1] = ix[2] - 1; w[3] = ix[2] - 1; u16* const z = (u16*)&b; z[0] = z[1] = z[2] = z[3] = z[4] = z[5] = v; z[6] = z[7] = 0;',
  'u16* const w = (u16*)&a; w[0] = ix[1] - 1; w[1] = ix[2] - 1; w[2] = ix[1] - 1; w[3] = ix[2] - 1; w[4] = ix[0] - 1; w[5] = ix[0] - 1; u16* const z = (u16*)&b; z[0] = z[1] = z[2] = z[3] = z[4] = z[5] = v; z[6] = z[7] = 0;',
  'u16* const w = (u16*)&a; w[0] = w[2] = ix[1] - 1; w[1] = w[3] = ix[2] - 1; w[4] = w[5] = ix[0] - 1; u16* const z = (u16*)&b; z[0] = z[1] = z[2] = z[3] = z[4] = z[5] = v; z[6] = z[7] = 0;']
  go('00e88f80',A+T.replace('ST',L[0]),[(str(i),(L[0],L[i])) for i in (1,2)],sh=0)
if w=='c':
  T='''struct T4 { int a, b, c, d; }; extern T4 tab[]; extern float ftb[];
struct Cy { char p[32]; hkV m_32, m_48, m_64, m_80; const hkV& at(int i) const { return (&m_32)[i]; } void f(const u16* ix, int n, hkV* o) const; };
void Cy::f(const u16* ix, int n, hkV* o) const { for (int i = 0; i < n; i++) { o->q = at(tab[ix[0]].a).q; union { float f[4]; V4 q; } s; s.f[0] = ftb[ix[0]]; o->q = vec_madd(m_80.q, vec_splat(s.q, 0), vec_sld(o->q, o->q, 0)); union { u32 u[4]; V4 q; } w; w.q = o->q; w.u[3] = ix[0] | 0x3f000000; o->q = w.q; ix++; o++; } }
// as ._ZNK2Cy1fEPKtiP3hkV 00d93b88
'''
  go('00d93b88',A+T,[('b',('at(tab[ix[0]].a).q','*(const V4*)((const char*)&m_32 + tab[ix[0]].a * 16)')),('c',('at(tab[ix[0]].a).q','((const hkV*)this)[tab[ix[0]].a + 2].q')),('d',('at(tab[ix[0]].a).q','((const Cy*)((const hkV*)this + tab[ix[0]].a))->m_32.q'))],sh=0)
if w=='d':
  T='''struct Cm { u8 t; char p[3]; int b; float m_8; int c; hkV m_16, m_32, m_48, m_64, m_80, m_96, m_112; }; struct Si { hkV m_0, m_16; };
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
void f_(const Si* s, Cm* p, u64 e) { Cm* end = (Cm*)0xffffffff; if (e) end = (Cm*)e; const V4 g = s->m_16.q; while (p < end) { switch ((int)p->t) { case 0: { hkV* const d = &p->m_16; hkV* const x = &p->m_64; hkV* const y = &p->m_80; const V4 k = sp(p->m_8); x->zero(); y->zero(); d->q = vec_madd(g, k, d->q); p++; break; } case 1: case 2: { p->m_64.zero(); p->m_80.zero(); p++; break; } case 3: return; default: __asm__ volatile ("tw 31,1,1"); } } }
// as ._Z2f_PK2SiP2Cmy 00fffae8
'''
  go('00fffae8',A+T,[('b',('(int)p->t','(s8)p->t'))],sh=0)
