from hv1 import *; from pm import PM2 as A; import itertools
w=sys.argv[1]; J=[]
if w=='a':
  s=A.replace('struct Tf4 {','TTT struct Tf5 { V4 q[4]; }; struct Tf6 { W w[4]; }; struct Rt { W r[3]; }; struct Tf7 { Rt r; W t; };\nstruct Tf4 {')+'''struct BS { u32 z[4]; float m_16; W m_32; void g(const TT& t, float r, Aa& o) const; };
static inline void ob(Aa& o, const TT& t, const W& h, float r) { BODY }
void BS::g(const TT& t, float r, Aa& o) const { ob(o, t, m_32, r + m_16); }
// as ._ZNK2BS1gERK3TfXfR2Aa 00d8a638
'''.replace('TT& ','TfX& ')
  s=s.replace('TTT','')
  init('00d8a638',s.replace('BODY','').replace('TfX','Tf4'))
  T={'5':[['t.q[%d]'%i for i in range(4)],['vec_ld(%d, (const float*)&t)'%(16*i) for i in range(4)],['((const V4*)&t)[%d]'%i for i in range(4)],['*(t.q + %d)'%i for i in range(4)]],'6':[['t.w[%d].q'%i for i in range(4)]],'7':[['t.r.r[0].q','t.r.r[1].q','t.r.r[2].q','t.t.q']],'4':[['t.c0.q','t.c1.q','t.c2.q','t.c3.q'],['vec_ld(%d, (const float*)&t)'%(16*i) for i in range(4)]]}
  res=[]
  for k,cs in T.items():
    JJ=[]
    for n,c in enumerate(cs):
      for i,sm in enumerate(['x.add(x, y); z.add(z, rr); W e; e.add(x, z); ','x.add(x, y); z.add(z, rr); x.add(x, z); W& e = x; ']):
        for j,f in enumerate(['W n; n.sub(zv(), e); o.b.q = vec_add(e.q, T); o.a.q = vec_add(n.q, T); ','W n; n.sub(zv(), e); o.a.q = vec_add(n.q, T); o.b.q = vec_add(e.q, T); ','W n; n.sub(zv(), e); n.q = vec_add(n.q, T); e.q = vec_add(e.q, T); o.a = n; o.b = e; ','W n; n.sub(zv(), e); n.q = vec_add(n.q, T); e.q = vec_add(e.q, T); o.b = e; o.a = n; ']):
          for m in range(2):
            P='x.q = vec_madd(vec_splat(h.q, 0), %s, ZERO()); y.q = vec_madd(vec_splat(h.q, 1), %s, ZERO()); z.q = vec_madd(vec_splat(h.q, 2), %s, ZERO()); '%tuple(c[:3])
            if m: P='const V4 c0 = %s, c1 = %s, c2 = %s; '%tuple(c[:3])+'x.q = vec_madd(vec_splat(h.q, 0), c0, ZERO()); y.q = vec_madd(vec_splat(h.q, 1), c1, ZERO()); z.q = vec_madd(vec_splat(h.q, 2), c2, ZERO()); '
            for v in range(2):
              JJ.append((s.replace('TfX','Tf'+k).replace('3TfX','3Tf'+k).replace('BODY','W x, y, z; '+P+'abs_(x, x); abs_(y, y); abs_(z, z); W rr; setall(rr, r); '+(sm if v==0 else sm.replace('add(x, y)','add(x, y)'))+f.replace('T',c[3])),(k,n,i,j,m)))
    gmk.Y='_ZNK2BS1gERK3Tf%sfR2Aa'%k; print('--',k); ev(JJ,out='hp/ku2a'+k,top=2)
if w=='c':
  s0='#include "wkc2.h"\n'+open(S+'/best/00f000d4.cpp').read(); i=s0.index('inline void SC::fw_c('); s=s0
  init('00f000d4',s)
  X=s0[i:s0.index('\n',i)]
  hlp=A[A.index('extern V4 hh_'):A.index('extern V4 hh_')+110]
  L=['sp(fst(vec_madd(isq2(LL), LL, z4())))','vec_splat(vec_madd(isq2(LL), LL, z4()), 0)']
  Q=['static inline V4 isq2(V4 l) { const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, z4()); const V4 h = vec_madd(r, hh_, z4()); return vec_sel(vec_madd(vec_nmsub(l, rr, O1), h, r), z4(), vec_cmpeq(z4(), l)); }']
  for a,l in enumerate(L):
    for o1 in ('oo_','((V4){1.0f,1.0f,1.0f,1.0f})'):
      for b,fl in enumerate(['if (!i.m_48) { c.c(2, i, o); return; } if (i.m_8) { XX c.c(2, i, o); }','if (i.m_48) { if (i.m_8) { XX c.c(2, i, o); } } else c.c(2, i, o);']):
        for d,x in enumerate(['const V4 l = dt3(i.m_224.q, i.m_224.q); const V4 k = %s; o.m_0.q = vec_madd(i.m_80.q, k, o.m_0.q);','const V4 l = dt3(i.m_224.q, i.m_224.q); o.m_0.q = vec_madd(i.m_80.q, %s, o.m_0.q);']):
          J.append((s.replace(X,'static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 sp(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float fst(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } extern V4 hh_; extern V4 oo_; '+Q[0].replace('O1',o1)+'\ninline void SC::fw_c(Cx& c, const Ci& i, u32 o_) { Co& o = *(Co*)o_; '+fl.replace('XX',x%l.replace('LL','l'))+' }'),(a,o1[:3],b,d)))
  J.append((s,'0')); ev(J,out='hp/ku2c',top=5); raw(open(S+'/hp/ku2c.cpp').read(),n=0,m=45)
