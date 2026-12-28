import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e51ef4'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
y0=re.sub(r'Cm_%s\(float a, float b\) \{[^}]*\}'%a,'Cm_%s() { m_0 = 23; m_16 = 48; } void s1(float a, float b) { m_32 = a; m_36 = b; } void s2(float a, float b) { m_36 = b; m_32 = a; }'%a,x)
o='fn_00e3c220(*w, c, new Cm_%s(x, y));'%a; assert o in y0
for q in ('Cm_X* n = new Cm_X; n->m_32 = x; n->m_36 = y; fn_00e3c220(*w, c, n);','Cm_X* n = new Cm_X; n->m_36 = y; n->m_32 = x; fn_00e3c220(*w, c, n);','m = new Cm_X; m->m_32 = x; m->m_36 = y; fn_00e3c220(*w, c, m);','Cm_X* n = new Cm_X; n->s1(x, y); fn_00e3c220(*w, c, n);','Cm_X* n = new Cm_X; n->s2(x, y); fn_00e3c220(*w, c, n);','Cm_X& n = *new Cm_X; n.m_32 = x; n.m_36 = y; fn_00e3c220(*w, c, &n);'):
  for b in (0,1):
    J.append((y0.replace(o,q.replace('X',a)),q))
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00c8f930'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
def rp(*z):
  y=x
  for u,v in z:
    assert u in y,u; y=y.replace(u,v)
  return y
F='Fe_%s* a[4];'%a
J+= [(rp((F+' for','for'),('const int sz = m_176[r];','%s const int sz = m_176[r];'%F)),'a first'),(rp((F+' for','for'),('while (k > h) {','%s while (k > h) {'%F)),'a before loop'),(rp(('const int sz = m_176[r];','int sz = m_176[r];')),'nc'),(rp(('const int sz = m_176[r]; const int t = m_36;','const int t = m_36; const int sz = m_176[r];')),'swap'),(rp(('c = 4; '+F+' for','c = 4; for'),('{ int c = k - h;','{ %s int c = k - h;'%F)),'a start'),(rp(('for (int i = 0; i < c; i++) a[i] = l.get();','l.gn((void**)a, c);')),'gn'),(rp(('m_4->fr((void**)a, c, sz, cl);','void** q = (void**)a; m_4->fr(q, c, sz, cl);')),'q'),(rp((F,'void* a[4];'),('fr((void**)a','fr(a')),'void'),(rp((F,'void* a[4];'),('fr((void**)a','fr(a'),('for (int i = 0; i < c; i++) a[i] = l.get();','l.gn(a, c);')),'void gn'),(rp(('for (int i = 0; i < c; i++) a[i] = l.get();','Fe_%s** q = a; for (int i = 0; i < c; i++) q[i] = l.get();'%a)),'q2'),(rp(('for (int i = 0; i < c; i++)','for (int i = c - 1; i >= 0; i--)')),'dn'),(rp(('fr((void**)a, c, sz','fr((void**)a, c, m_176[r]')),'sz inl')]
sy='_ZN11Tm_%s2dcEPvi2Cl'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print(sorted((r[0],J[r[2]][1]) for r in R))
