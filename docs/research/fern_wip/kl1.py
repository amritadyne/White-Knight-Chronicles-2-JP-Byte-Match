from hv1 import *; from pm import PM as A; import itertools
w=sys.argv[1]
if w=='b':
  s=A+'''struct Tr { W t, r, s; };
static inline V4 dup(V4 d) { return vec_splat(hsum(d), 0); }
RD
QM
struct Vb { char p[16]; int m_16, a, b, c, d; Tr* m_36; int m_40; void f(int off, const Tr& x); };
void Vb::f(int off, const Tr& x) { for (int i = 0; i < m_40 / m_16; i++) { Tr& e = m_36[m_16 * i + off]; BODY } }
// as ._ZN2Vb1fEiRK2Tr 00f819d0
'''
  init('00f819d0',s.replace('RD','').replace('QM','').replace('BODY',''))
  p1=['const V4 w = vec_splat(q, 3);','const V4 d = dup(vec_madd(q, v.q, ZERO()));','W c; c.crs(q_, v);','V4 r = vec_madd(v.q, vec_madd(w, w, kh), ZERO());']
  RD=[]
  for p in itertools.permutations(range(4)):
    if p.index(3)<p.index(0): continue
    RD.append('inline void rd(W& o, const W& q_, const W& v) { const V4 q = q_.q; '+' '.join(p1[k] for k in p)+' r = vec_madd(d, q, r); r = vec_madd(w, c.q, r); o.q = vec_add(r, r); }')
  QM=['inline void qm(W& o, const W& a, const W& b) { W c; c.crs(a, b); V4 x = vec_madd(b.q, vec_splat(a.q, 3), c.q); x = vec_madd(a.q, vec_splat(b.q, 3), x); const V4 d = vec_madd(a.q, b.q, ZERO()); const V4 s = vec_sub(d, dup(d)); o.q = vec_sel(x, s, kw); }',
      'inline void qm(W& o, const W& a, const W& b) { const V4 d = vec_madd(a.q, b.q, ZERO()); W c; c.crs(a, b); V4 x = vec_madd(b.q, vec_splat(a.q, 3), c.q); x = vec_madd(a.q, vec_splat(b.q, 3), x); const V4 s = vec_sub(d, dup(d)); o.q = vec_sel(x, s, kw); }']
  B=['const Tr y = e; W p; rd(p, x.r, y.t); e.t.add(x.t, p); e.s.mul4(x.s, y.s); qm(e.r, x.r, y.r);','W p; rd(p, x.r, e.t); W s; s.mul4(x.s, e.s); const W r = e.r; e.t.add(x.t, p); e.s = s; qm(e.r, x.r, r);','const Tr y = e; W p; rd(p, x.r, y.t); e.t.add(x.t, p); qm(e.r, x.r, y.r); e.s.mul4(x.s, y.s);','const Tr y = e; Tr z; W p; rd(p, x.r, y.t); z.t.add(x.t, p); z.s.mul4(x.s, y.s); e.t = z.t; e.s = z.s; qm(e.r, x.r, y.r);','W p; rd(p, x.r, e.t); const W r = e.r; const W s = e.s; e.t.add(x.t, p); e.s.mul4(x.s, s); qm(e.r, x.r, r);']
  J=[(s.replace('RD',a).replace('QM',b).replace('BODY',c),(i,j,k)) for (i,a),(j,b),(k,c) in itertools.product(enumerate(RD),enumerate(QM),enumerate(B))]
  ev(J,out='hp/kl1b',top=6); r=open(S+'/hp/kl1b.cpp').read()
if w=='a':
  s=open(S+'/hp/ki5.cpp').read(); init('00cc0ca4',s); j=s.index('int f_('); s2=A+'struct F4v { float f[4]; };\n'+s[j:]; J=[(s,'old'),(s2,'new')]
  for r in ('typedef union { V4 q; float f[4]; int i[4]; } UF;',): pass
  for a in ('M3 r; ','M3 r; W& x = r.a; ','M3 r; W& x = r.col(0); '):
    for b in ('((UF&)r).f','((UF&)r.a).f','((UF&)x).f','x_.f'):
      if 'x)' in b and '&' not in a.replace('UF&',''): continue
      t=s2.replace('M3 r; ',a+('UF& x_ = (UF&)r; ' if b=='x_.f' else ''),1).replace('((UF&)r).f',b).replace('((UF&)r).i',b[:-1]+'i'); J.append((t,(a[-12:],b)))
  ev(J,out='hp/kl1a',top=6); r=open(S+'/hp/kl1a.cpp').read()
raw(r,n=0,m=50)
