from hv1 import *; from cds import cds; from pm import PM as A; import itertools
w=sys.argv[1]
if w=='a':
  s=open(S+'/hp/ki2a.cpp').read(); init('00cc0ca4',s); i=s.index('{',s.index('int f_('))+1; e=s.index('}\n// as'); J=[]
  Ma=['((const UF&)m).f[%d]','((const UF&)m.a).f[%d]','((const float*)&m)[%d]','(&m.a)->at(%d)','((const F4v*)&m)->f[%d]']
  R_=[('r.a','r.col(1)','r.col(2)'),('r.col(0)','r.col(1)','r.col(2)'),('(W&)r','r.col(1)','r.col(2)')]
  RT=['return m.col(0).eq3(r.col(0), t) && m.col(1).eq3(r.col(1), t) && m.col(2).eq3(r.col(2), t);','return m.col(0).eq3(x, t) && m.col(1).eq3(y, t) && m.col(2).eq3(z, t);','if (!m.col(0).eq3(r.col(0), t)) return 0; if (!m.col(1).eq3(r.col(1), t)) return 0; return m.col(2).eq3(r.col(2), t);']
  AC=['((UF&)%s).f[%d]','%s.at(%d)']
  for (a,ma),(b,rr),(c,rt),(d,ac),(f,sm) in itertools.product(enumerate(Ma),enumerate(R_),enumerate(RT),enumerate(AC),enumerate([('m.b','m.c'),('m.col(1)','m.col(2)')])):
    b_=''
    for x in 'x0=a0;y1=b1;z2=c2;Wx;Wy;Wz;x1=b0;y0=a1;x2=c0;z0=a2;y2=c1;z1=b2'.split(';'):
      if x[0]=='W': b_+='((UF&)%s).i[3] = 0; '%x[1]
      else: b_+='%s = %s; '%(ac%(x[0],int(x[1])),ma%int(x[4]) if x[3]=='a' else ac.replace('(UF&)','(const UF&)')%(x[3],int(x[4])))
    j=s.index('int f_('); J.append((s[:j]+'struct F4v { float f[4]; };\n'+s[j:i]+' M3 r; W& x = %s; W& y = %s; W& z = %s; const W& b = %s; const W& c = %s; '%(rr+sm)+b_+rt+s[e:],(a,b,c,d,f)))
  ev(J,out='hp/ki3a',top=5); r=open(S+'/hp/ki3a.cpp').read()
if w=='b':
  s=open(S+'/hp/ki2b.cpp').read(); init('00f819d0',s); i=s.index('for (int i = 0'); e=s.index('}\n// as'); J=[]
  H=['for (int i = 0; i < m_40 / m_16; i++) { ','for (int i = 0; i < num(); i++) { ']
  X=['Tr& e = ((Tr*)m_36)[%s]; ','Tr& e = *((Tr*)m_36 + (%s)); ','Tr& e = *(Tr*)((char*)m_36 + (%s) * 48); ','Tr* const b_ = (Tr*)m_36; Tr& e = b_[%s]; ','Tr& e = at(%s); ']
  I=['m_16 * i + off','i * m_16 + off','off + m_16 * i','off + i * m_16']
  B=['const Tr y = e; W p; rd(p, x.r, y.t); e.t.add(x.t, p); e.s.mul4(x.s, y.s); qm(e.r, x.r, y.r); ','W p; rd(p, x.r, e.t); W s; s.mul4(x.s, e.s); const W r = e.r; e.t.add(x.t, p); e.s = s; qm(e.r, x.r, r); ','const W et = e.t, er = e.r, es = e.s; W p; rd(p, x.r, et); e.t.add(x.t, p); e.s.mul4(x.s, es); qm(e.r, x.r, er); ','const Tr y = e; W p; rd(p, x.r, y.t); W s; s.mul4(x.s, y.s); e.t.add(x.t, p); e.s = s; qm(e.r, x.r, y.r); ']
  for (h,hh),(a,x),(b,y),(c,z) in itertools.product(enumerate(H),enumerate(X),enumerate(I),enumerate(B)):
    J.append((s[:i].replace('void f(int off','int num() const { return m_40 / m_16; } Tr& at(int k) { return ((Tr*)m_36)[k]; } void f(int off')+hh+x%y+z+'} '+s[e:],(h,a,b,c)))
  ev(J,out='hp/ki3b',top=8); r=open(S+'/hp/ki3b.cpp').read()
raw(r,n=0,m=40)
