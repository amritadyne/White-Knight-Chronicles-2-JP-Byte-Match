from hv1 import *; from cds import cds; from pm import PM as A; import itertools
w=sys.argv[1]
if w=='a':
  s=open(S+'/hp/ki1a.cpp').read(); init('00cc0ca4',s); i=s.index('{',s.index('int f_('))+1; e=s.index('}\n// as'); J=[]
  D1=['const W& a = m.col(0); const W& b = m.col(1); const W& c = m.col(2); ','const W& a = m.a; const W& b = m.b; const W& c = m.c; ']
  D2=['W& x = r.col(0); W& y = r.col(1); W& z = r.col(2); ','W& x = r.a; W& y = r.b; W& z = r.c; ']
  AC=['((F4&)%s).%s','((const UF&)%s).f[%d]','((V3&)%s).e(%d)','(*(F4*)&%s).%s']
  ST='x0=a0;y1=b1;z2=c2;Wx;Wy;Wz;x1=b0;y0=a1;x2=c0;z0=a2;y2=c1;z1=b2'.split(';')
  RT=['return a.eq3(x, t) && b.eq3(y, t) && c.eq3(z, t);','return m.col(0).eq3(r.col(0), t) && m.col(1).eq3(r.col(1), t) && m.col(2).eq3(r.col(2), t);','const M3& r2 = r; return m.a.eq3(r2.a, t) && m.b.eq3(r2.b, t) && m.c.eq3(r2.c, t);']
  P='struct F4 { float x, y, z; int w; }; struct V3 { float f[4]; float& e(int i) { return f[i]; } const float& e(int i) const { return f[i]; } };\n'
  for (n,ac),(p,d1),(q,d2),(o,rt),u in itertools.product(enumerate(AC),enumerate(D1),enumerate(D2),enumerate(RT),range(2)):
    def g(v,k): 
      z=ac%(v,'xyz'[k]) if '.%s' in ac else ac%(v,k)
      return z.replace('const ','') if v in 'xyz' else z
    b=''
    for x in ST:
      if x[0]=='W': b+='((F4&)%s).w = 0; '%x[1]
      else: b+='%s = %s; '%(g(x[0],int(x[1])),g(x[3],int(x[4])))
    h='struct M3v { };\n' if 0 else ''
    dd=d1+d2 if u else d2+d1
    j=s.index('int f_('); J.append((s[:j]+P+s[j:i]+' M3 r; '+dd+b+rt+s[e:],(n,p,q,o,u)))
  ev(J,out='hp/ki2a',top=5); r=open(S+'/hp/ki2a.cpp').read()
if w=='b':
  s=open(S+'/hp/ki1b.cpp').read(); init('00f819d0',s); i=s.index('for (int i = 0'); e=s.index('}\n// as'); J=[]
  X=['Tr& e = ((Tr*)m_36)[m_16 * i + off]; ','Tr* const p_ = &((Tr*)m_36)[m_16 * i + off]; Tr& e = *p_; ','Tr& e = m_36_(m_16 * i + off); ']
  B=['const Tr y = e; W p; rd(p, x.r, y.t); e.t.add(x.t, p); e.s.mul4(x.s, y.s); qm(e.r, x.r, y.r); ','const Tr y = e; Tr z; W p; rd(p, x.r, y.t); z.t.add(x.t, p); z.s.mul4(x.s, y.s); e.t = z.t; e.s = z.s; qm(e.r, x.r, y.r); ','const Tr y = e; ml(e, x, y); ','const Tr y = e; W p; rd(p, x.r, y.t); W s; s.mul4(x.s, y.s); e.t.add(x.t, p); e.s = s; qm(e.r, x.r, y.r); ','const Tr y = e; W p; rd(p, x.r, y.t); e.t.add(p, x.t); e.s.mul4(y.s, x.s); qm(e.r, x.r, y.r); ','const Tr y(e); W p; W s; s.mul4(x.s, y.s); rd(p, x.r, y.t); e.t.add(x.t, p); e.s = s; qm(e.r, x.r, y.r); ']
  def sub(fn,alts):
    m=re.search(r'inline void %s\(.*\n'%fn,s)[0]; return m,alts
  rd0=re.search(r'inline void rd\(.*\n',s)[0]; qm0=re.search(r'inline void qm\(.*\n',s)[0]
  RD=[rd0,'inline void rd(W& o, const W& q_, const W& v) { const V4 q = q_.q; const V4 w = vec_splat(q, 3); const V4 d = dup(vec_madd(q, v.q, ZERO())); W c; c.crs(q_, v); V4 r = vec_madd(v.q, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c.q, r); o.q = vec_add(r, r); }\n',
   'inline void rd(W& o, const W& q_, const W& v) { const V4 q = q_.q; const V4 d = dup(vec_madd(q, v.q, ZERO())); const V4 w = vec_splat(q, 3); W c; c.crs(q_, v); V4 r = vec_madd(v.q, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c.q, r); o.q = vec_add(r, r); }\n']
  QM=[qm0,qm0.replace('const V4 d = vec_madd(a.q, b.q, ZERO()); ','',1).replace('W c; c.crs(a, b);','const V4 d = vec_madd(a.q, b.q, ZERO()); W c; c.crs(a, b);')]
  for (a,x),(b,y),(c,r),(d,q) in itertools.product(enumerate(X),enumerate(B),enumerate(RD),enumerate(QM)):
    t=s[:i].replace(rd0,r).replace(qm0,q).replace('struct Vb {','inline void ml(Tr& e, const Tr& x, const Tr& y); struct Vb {').replace('void f(int off','Tr& m_36_(int i) { return ((Tr*)m_36)[i]; } void f(int off').replace('void Vb::f(','inline void ml(Tr& e, const Tr& x, const Tr& y) { rd(e.t, x.r, y.t); e.t.add(x.t, e.t); e.s.mul4(x.s, y.s); qm(e.r, x.r, y.r); }\nvoid Vb::f(')
    J.append((t+'for (int i = 0; i < m_40 / m_16; i++) { '+x+y+'} '+s[e:],(a,b,c,d)))
  ev(J,out='hp/ki2b',top=5); r=open(S+'/hp/ki2b.cpp').read()
raw(r,n=0,m=60)
