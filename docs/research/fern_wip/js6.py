from hv1 import *; from hpre import H; from oclimb import *
A=H(); w=sys.argv[1]
if w=='b':
  def T(q): return A+'''typedef vector unsigned short V8;
void f_(void* q, V8* p, int n, u16 v, const int* ix) { u16 a[8] __attribute__((aligned(16))); union { V8 q; u16 u[8]; } b; '''+' '.join(q)+'''
 const V8 l = *(const V8*)a; const V8 k = b.q; V8* const e = p + n; while (p < e) { *p = vec_add(*p, vec_and((V8)vec_cmpgt(*p, l), k)); p++; } }
// as ._Z2f_PvPU8__vectortitPKi 00e88f80
'''
  st=['a[5] = a[4] = ix[0] - 1;','a[0] = ix[1] - 1;','a[2] = ix[1] - 1;','a[1] = ix[2] - 1;','a[3] = ix[2] - 1;']+['b.u[%d] = %s;'%(i,'v' if i<6 else '0') for i in range(8)]
  init('00e88f80',T(st)); r=climb(T,st,90,1,'hp/js6b'); raw(r,n=0,m=40)
if w=='c':
  T='''struct T4 { int a, b, c, d; }; extern T4 tab[]; extern float ftb[];
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
struct Cy { char p[32]; hkV m_32, m_48, m_64, m_80; const hkV& at(int i) const { return (&m_32)[i]; } void f(const u16* ix, int n, hkV* o) const; };
void Cy::f(const u16* ix, int n, hkV* o) const { for (int i = 0; i < n; i++) { o->q = at(tab[ix[0]].a).q; X union { u32 u[4]; V4 q; } w; w.q = o->q; w.u[3] = ix[0] | 0x3f000000; o->q = w.q; ix++; o++; } }
// as ._ZNK2Cy1fEPKtiP3hkV 00d93b88
'''
  init('00d93b88',A+T); X=['o->q = vec_madd(m_80.q, sp(ftb[ix[0]]), vec_sld(o->q, o->q, 0));','const V4 a = vec_sld(o->q, o->q, 0); o->q = vec_madd(m_80.q, sp(ftb[ix[0]]), a);','const V4 s = sp(ftb[ix[0]]); o->q = vec_madd(m_80.q, s, vec_sld(o->q, o->q, 0));','V4 q = o->q; q = vec_sld(q, q, 0); const V4 s = sp(ftb[ix[0]]); o->q = vec_madd(m_80.q, s, q);','const V4 q = o->q; const V4 s = sp(ftb[ix[0]]); const V4 m = m_80.q; o->q = vec_madd(m, s, vec_sld(q, q, 0));','const V4 s = sp(ftb[ix[0]]); const V4 m = m_80.q; const V4 q = o->q; const V4 r = vec_sld(q, q, 0); o->q = vec_madd(m, s, r);','const V4 s = sp(ftb[ix[0]]); o->q = vec_madd(s, m_80.q, vec_sld(o->q, o->q, 0));','V4 s; { union { float f[4]; V4 q; } m; m.f[0] = ftb[ix[0]]; s = m.q; } o->q = vec_madd(m_80.q, vec_splat(s, 0), vec_sld(o->q, o->q, 0));',
  'V4 q = o->q; q = vec_madd(m_80.q, sp(ftb[ix[0]]), vec_sld(q, q, 0)); o->q = q;','V4 z = o->q; V4 q = vec_sld(z, z, 0); { V4 s = sp(ftb[ix[0]]); q = vec_madd(m_80.q, s, q); } o->q = q;']
  J=[(A+T.replace('X',x),i) for i,x in enumerate(X)]
  for i,x in enumerate(X): J.append((A+T.replace('X',x).replace('vec_splat(m.q, 0)','vec_perm(m.q, m.q, (vector unsigned char)vec_splat_u32(0))'),'p%d'%i)); J.append((A+T.replace('X',x).replace('return vec_splat(m.q, 0)','V4 r = m.q; r = vec_splat(r, 0); return r'),'r%d'%i))
  ev(J,out='hp/v_00d93b88')
if w=='d':
  T='''struct Cm { %s char p[3]; int b; float m_8; int c; hkV m_16, m_32, m_48, m_64, m_80, m_96, m_112; }; struct Si { hkV m_0, m_16; };
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
void f_(const Si* s, Cm* p, u64 e) { %s while (p < end) { switch (%s) { case 0: { const V4 k = sp(p->m_8); p->m_64.zero(); p->m_80.zero(); p->m_16.q = vec_madd(s->m_16.q, k, p->m_16.q); p++; break; } case 1: case 2: { p->m_64.zero(); p->m_80.zero(); p++; break; } case 3: return; default: __asm__ volatile ("tw 31,1,1"); } } }
// as ._Z2f_PK2SiP2Cmy 00fffae8
'''
  J=[]
  E=['Cm* end = (Cm*)0xffffffff; if (e) end = (Cm*)e;','Cm* end = e ? (Cm*)e : (Cm*)-1;','Cm* end = (Cm*)e; if (!e) end = (Cm*)-1;','Cm* const end = (Cm*)(e ? e : (u64)-1);']
  D=[('u8 t;','p->t'),('u8 t;','(int)p->t'),('enum Ty { Am = -1, A0 }; u8 t; Ty g() const { return (Ty)t; }','p->g()'),('u8 t; int g() const { return t; }','p->g()'),('enum Ty { A0, A1, A2, A3 }; u8 t; Ty g() const { return (Ty)t; }','p->g()')]
  for i,x in enumerate(E):
    for j,(a,b) in enumerate(D): J.append((A+T%(a,x,b),(i,j)))
  init('00fffae8',J[0][0]); ev(J,out='hp/v_00fffae8')
