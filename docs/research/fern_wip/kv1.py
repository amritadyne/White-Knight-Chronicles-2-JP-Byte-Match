from hv1 import *; from pm import PM2 as A; import itertools
w=sys.argv[1]; J=[]
if w=='a':
  s=A+'''struct R3 : M3 { hkBool eq(const R3& o, float e) const { return a.eq3(o.a, e) && b.eq3(o.b, e) && c.eq3(o.c, e); } }; struct T2 { W z[2]; R3 r; };
hkBool f_(PRM) { RT }
// as .SYM 00da05d0
'''
  init('00da05d0',s)
  for y,p in (('_Z2f_RK2T2S1_','const T2& a, const T2& b'),('_Z2f_PK2T2S1_','const T2* a_, const T2* b_')):
    gmk.Y=y; JJ=[]
    for r in ('return a.r.eq(b.r, 0.001f);','const R3& x = a.r; const R3& y = b.r; return x.eq(y, 0.001f);','return a.r.a.eq3(b.r.a, 0.001f) && a.r.b.eq3(b.r.b, 0.001f) && a.r.c.eq3(b.r.c, 0.001f);'):
      for g in range(2):
        q=s.replace('PRM',p).replace('SYM',y).replace('RT',('const T2& a = *a_; const T2& b = *b_; ' if '*' in p else '')+r)
        if g: q=q.replace('o.b, e','o.col(1), e').replace('o.c, e','o.col(2), e').replace('b.eq3(o','col(1).eq3(o').replace('c.eq3(o','col(2).eq3(o')
        JJ.append((q,(y[-5:],r[:20],g)))
    ev(JJ,out='hp/kv1a'+y[5],top=3)
    raw(open(S+'/hp/kv1a%s.cpp'%y[5]).read(),n=0,m=30)
  sys.exit()
if w=='b':
  s=A+'''struct Rt { W r[3]; }; struct Tf7 { Rt r; W t; }; struct Sh { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void q(const Aa& a, void* o) const; };
struct HF { const Sh* m_0; void g(const TT& t, const W& h, float r, void* o) const; };
static inline void ob(Aa& o, const TT& t, const W& h, float r) { BODY }
void HF::g(const TT& t, const W& h, float r, void* o) const { CALL }
// as ._ZNK2HF1gERK3TT_RK1WfPv 00de2964
'''
  init('00de2964',s.replace('BODY','').replace('CALL','').replace('TT& ','Tf4& ').replace('3TT_','3Tf4'))
  for k,c in (('4',['t.c0.q','t.c1.q','t.c2.q','t.c3.q']),('4',['t.col(%d).q'%i for i in range(4)]),('7',['t.r.r[0].q','t.r.r[1].q','t.r.r[2].q','t.t.q'])):
    if k=='7': continue
    for i,sm in enumerate(['x.add(x, y); z.add(z, rr); W e; e.add(x, z); ']):
      for j,f in enumerate(['W n; n.sub(zv(), e); o.b.q = vec_add(e.q, T); o.a.q = vec_add(n.q, T); ','W n; n.sub(zv(), e); o.a.q = vec_add(n.q, T); o.b.q = vec_add(e.q, T); ','W n; n.sub(zv(), e); n.q = vec_add(n.q, T); e.q = vec_add(e.q, T); o.a = n; o.b = e; ','o.a.sub(zv(), e); o.a.q = vec_add(o.a.q, T); o.b.q = vec_add(e.q, T); ']):
        for l,cl in enumerate(['Aa a; ob(a, t, h, r); m_0->q(a, o);','const Sh* s = m_0; Aa a; ob(a, t, h, r); s->q(a, o);']):
          J.append((s.replace('TT& ','Tf%s& '%k).replace('3TT_','3Tf'+k).replace('CALL',cl).replace('BODY','W x, y, z; x.q = vec_madd(vec_splat(h.q, 0), %s, ZERO()); y.q = vec_madd(vec_splat(h.q, 1), %s, ZERO()); z.q = vec_madd(vec_splat(h.q, 2), %s, ZERO()); '%tuple(c[:3])+'abs_(x, x); abs_(y, y); abs_(z, z); W rr; setall(rr, r); '+sm+f.replace('T',c[3])),(c[0],j,l)))
if w=='c':
  s=A+'''struct PC { u32 z[8]; Ar<W> m_32; Ar<float> m_44; void ad(const W& p); };
static inline float dist(const W& a, const W& b) { W d; d.sub(a, b); return d.len(); }
void PC::ad(const W& p) { BODY }
// as ._ZN2PC2adERK1W 00e58398
'''
  init('00e58398',s.replace('BODY','').replace('d.len()','0'))
  LN=['inline float len() const { const V4 l = hsum(vec_madd(q, q, ZERO())); return fst(vec_madd(isq(l), l, ZERO())); }','inline SR lenS() const { const V4 l = hsum(vec_madd(q, q, ZERO())); return SR(vec_madd(isq(l), l, ZERO())); }']
  B=[]
  for pb in ('m_32.pb(p); ','m_32.ex() = p; ','m_32.ex2() = p; '):
    for n in ('if (m_32.size() == 1) { m_44.PB(0.0f); return; } ','if (m_32.size() == 1) { m_44.PB(0.0f); } else { '):
      for d in ('W d; d.sub(p, m_32[m_32.size() - 2]); const float l = d.lsum(m_44[m_44.size() - 1]); m_44.PB(l); ','W d; d.sub(p, m_32[m_32.size() - 2]); m_44.PB(d.lsum(m_44[m_44.size() - 1])); ','const int n = m_32.size(); W d; d.sub(p, m_32[n - 2]); const float l = d.lsum(m_44[m_44.size() - 1]); m_44.PB(l); '):
        for PB in ('pb(@)','ex() = @','ex2() = @'):
          x=pb+n+d+('}' if 'else' in n else ''); x=re.sub(r'PB\((.*)\); ?(?=return|\}|$)',lambda m:PB.replace('@',m[1])+'; ',x) if 0 else x
          y='';i=0
          while i<len(x):
            if x.startswith('PB(',i):
              dd=0;k=i+2
              while True:
                if x[k]=='(': dd+=1
                if x[k]==')':
                  dd-=1
                  if dd==0: break
                k+=1
              y+=PB.replace('@',x[i+3:k]); i=k+1
            else: y+=x[i]; i+=1
          B.append(y)
  LS=['inline float lsum(float f) const { const V4 l = hsum(vec_madd(q, q, ZERO())); UF u; u.f[0] = f; return fst(vec_add(vec_madd(IS(l), l, ZERO()), u.q)); }','inline float lsum(float f) const { UF u; u.f[0] = f; const V4 l = hsum(vec_madd(q, q, ZERO())); return fst(vec_add(vec_madd(IS(l), l, ZERO()), u.q)); }','inline float lsum(float f) const { const V4 l = hsum(vec_madd(q, q, ZERO())); UF u; u.f[0] = f; return fst(vec_add(u.q, vec_madd(IS(l), l, ZERO()))); }']
  isd='static inline V4 isqf(V4 l);'
  for (a,b),(c,l) in itertools.product(enumerate(B),enumerate(LS)):
    J.append((s.replace('return d.len();','return 0;').replace('inline float dot3(',l.replace('IS(','isq0(')+' inline float dot3(',1).replace('struct W;','struct W; static inline V4 isq0(V4 l) { extern V4 hh_; const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, ZERO()); const V4 h = vec_madd(r, hh_, ZERO()); return vec_sel(vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r), ZERO(), vec_cmpeq(ZERO(), l)); }',1).replace('BODY',b),(a,c)))
print(len(J)); ev(J,out='hp/kv1'+w,top=5); raw(open(S+'/hp/kv1%s.cpp'%w).read(),n=0,m=45)
