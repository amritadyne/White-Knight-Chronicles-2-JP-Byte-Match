from hv1 import *; from pm import PM2 as A; import itertools
w=sys.argv[1]; J=[]
if w=='a':
  s=A+'''struct BS { u32 z[4]; float m_16; W m_32; void g(const Tf4& t, float r, Aa& o) const; };
static inline void ob(Aa& o, const Tf4& t, const W& h, float r) { BODY }
void BS::g(const Tf4& t, float r, Aa& o) const { ob(o, t, m_32, r + m_16); }
// as ._ZNK2BS1gERK3Tf4fR2Aa 00d8a638
'''
  init('00d8a638',s.replace('BODY',''))
  for c in (('col(0)','col(1)','col(2)','col(3)'),('c0','col(1)','col(2)','col(3)')):
    for ab in ('abs_(x, x); abs_(y, y); abs_(z, z); ',):
      for i,sm in enumerate(['x.add(x, y); z.add(z, rr); W e; e.add(x, z); ','W e; e.add(x, y); z.add(z, rr); e.add(e, z); ']):
        for j,f in enumerate(['W n; n.sub(zv(), e); o.b.add(e, T); o.a.add(n, T); ','W n; n.sub(zv(), e); o.a.add(n, T); o.b.add(e, T); ','o.b.add(e, T); o.a.sub(T, e); ','const W& m = T; W n; n.sub(zv(), e); o.b.add(e, m); o.a.add(n, m); ']):
          J.append((s.replace('BODY','W x, y, z; x.q = vec_madd(vec_splat(h.q, 0), t.%s.q, ZERO()); y.q = vec_madd(vec_splat(h.q, 1), t.%s.q, ZERO()); z.q = vec_madd(vec_splat(h.q, 2), t.%s.q, ZERO()); '%c[:3]+ab+'W rr; setall(rr, r); '+sm+f.replace('T','t.'+c[3])),(c[0],i,j)))
if w=='b':
  s=A+'''struct Tr; extern const Tr idv __asm__("lbl_015571c0"); struct Sh { virtual ~Sh(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void ga(const Tr& t, float f, Aa& o) const; };
struct CL { u32 z[8]; W m_32, m_48; bool m_64; Ar<const Sh*> m_68; void su(bool b); };
void CL::su(bool b) { BODY }
// as ._ZN2CL2suEb 00de4f68
'''
  init('00de4f68',s.replace('BODY',''))
  s=s.replace('inline void zero()','inline void mi(const W& a, const W& b) { q = vec_min(a.q, b.q); } inline void ma(const W& a, const W& b) { q = vec_max(a.q, b.q); } inline void sa(float f) { q = sp(f); } inline void zero()')
  D=['Aa r; r.a.sa(3.40282e+38f); r.b.sa(-3.40282e+38f); ','Aa r; setall(r.a, 3.40282e+38f); setall(r.b, -3.40282e+38f); ','V4 mn = sp(3.40282e+38f), mx = sp(-3.40282e+38f); ','W mn, mx; mn.sa(3.40282e+38f); mx.sa(-3.40282e+38f); ']
  U=[['r.a.mi(r.a, a.a); r.b.ma(r.b, a.b); ','r.b.ma(r.b, a.b); r.a.mi(r.a, a.a); ']]*2+[['mn = vec_min(mn, a.a.q); mx = vec_max(mx, a.b.q); ']]+[['mn.mi(mn, a.a); mx.ma(mx, a.b); ','mx.ma(mx, a.b); mn.mi(mn, a.a); ']]
  E=[['r.ce(m_48); r.ha(m_32); ','m_48.q = vec_madd(half_(), vec_add(r.a.q, r.b.q), ZERO()); m_32.q = vec_madd(half_(), vec_sub(r.b.q, r.a.q), ZERO()); ']]*2+[['m_48.q = vec_madd(half_(), vec_add(mn, mx), ZERO()); m_32.q = vec_madd(half_(), vec_sub(mx, mn), ZERO()); ']]+[['m_48.q = vec_madd(half_(), vec_add(mn.q, mx.q), ZERO()); m_32.q = vec_madd(half_(), vec_sub(mx.q, mn.q), ZERO()); ','W c, d; c.add(mn, mx); d.sub(mx, mn); m_48.q = vec_madd(half_(), c.q, ZERO()); m_32.q = vec_madd(half_(), d.q, ZERO()); ']]
  for i in range(4):
    for (a,u),(b,e),t in itertools.product(enumerate(U[i]),enumerate(E[i]),range(2)):
      for ty in ('bool','char','int','unsigned long'):
        J.append((s.replace('BODY','m_64 = b; '+('if (b) { ' if t==0 else 'if (!b) return; { ')+D[i]+'for (int i = 0; i < m_68.size(); i++) { Aa a; m_68[i]->ga(idv, 0.0f, a); '+u+'} '+e+'}'),(i,a,b,t)))
        break
if w=='c':
  s=A+'''struct Ci { u32 z[2]; bool m_8; u32 y[9]; bool m_48; W m_64, m_80; u8 g[128]; W m_224; }; struct Cx; struct SC;
extern "C" void fn_00eff394(Cx* c, int k, const Ci* i, W* o);
void f_(SC* s, Cx& c, const Ci& i, W& o) { BODY }
// as ._Z2f_P2SCR2CxRK2CiR1W 00f000d4
'''
  init('00f000d4',s.replace('BODY',''))
  L=['sp(fst(vec_madd(isq(LL), LL, ZERO())))','vec_splat(vec_madd(isq(LL), LL, ZERO()), 0)']
  for a,l in enumerate(L):
    for b,m in enumerate(['const V4 l = hd(i.m_224, i.m_224); const V4 k = %s; ','const V4 l = hd(i.m_224, i.m_224); const V4 k = %s; '.replace('const V4 l','V4 l')]):
      for c,x in enumerate(['o.q = vec_madd(i.m_80.q, k, o.q); ','W d; muls(d, i.m_80, k); o.add(o, d); ','{ const V4 oo = o.q; o.q = vec_madd(i.m_80.q, k, oo); } ']):
        for d,t in enumerate(['if (!i.m_48) { CALL; return; } if (i.m_8) { XX CALL; }','if (i.m_48) { if (!i.m_8) return; XX } CALL;','if (i.m_48) { if (i.m_8) { XX CALL; } } else CALL;','if (!i.m_48) CALL; else if (i.m_8) { XX CALL; }','if (i.m_48) { if (!i.m_8) return; XX CALL; } else { CALL; }']):
          J.append((s.replace('BODY',t.replace('XX',m%l.replace('LL','l')+x).replace('CALL','fn_00eff394(&c, 2, &i, &o)')),(a,b,c,d)))
print(len(J)); ev(J,out='hp/ku1'+w,top=5); raw(open(S+'/hp/ku1%s.cpp'%w).read(),n=0,m=45)
