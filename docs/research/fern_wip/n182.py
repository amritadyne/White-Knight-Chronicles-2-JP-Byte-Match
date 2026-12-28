import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e51ef4'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
m=re.search(r'struct Cm_%s \{.*?\} \}; '%a,x) or re.search(r'struct Cm_%s \{.*?\}; '%a,x); old=x[m.start():x.index('extern "C" Cm_%s*'%a)]; print(old)
op='static void* operator new(unsigned int) { return &alr(MT, 3, 44); }'
def cl(ctorB,ctorD,mid=''):
  return 'struct Bm_X { u16 m_0; u16 y[7]; u16 m_16; %s }; %s struct Cm_X : %s { u32 zz[3]; float m_32, m_36; %s %s }; '%(ctorB,mid,'Bn_X' if mid else 'Bm_X',ctorD,op)
V=[cl('Bm_X(int t, int n) { m_0 = t; m_16 = n; }','Cm_X(float a, float b) : Bm_X(23, 48) { m_32 = a; m_36 = b; }'),
 cl('Bm_X(int t, int n) : m_0(t), m_16(n) {}','Cm_X(float a, float b) : Bm_X(23, 48), m_32(a), m_36(b) {}'),
 cl('Bm_X(int t) { m_0 = t; }','Cm_X(float a, float b) : Bm_X(23) { m_16 = 48; m_32 = a; m_36 = b; }'),
 cl('Bm_X(int t) { m_0 = t; }','Cm_X(float a, float b) : Bn_X(23) { m_16 = 48; m_32 = a; m_36 = b; }','struct Bn_X : Bm_X { Bn_X(int t) : Bm_X(t) {} };'),
 cl('Bm_X(int t, int n) { m_0 = t; m_16 = n; }','Cm_X(float a, float b) : Bn_X(23, 48) { m_32 = a; m_36 = b; }','struct Bn_X : Bm_X { Bn_X(int t, int n) : Bm_X(t, n) {} };')]
fi=re.search(r'Cm_%s\* m = fn_00e3b2f0.*?\}(?: else \{[^}]*\})?'%a,x[x.index('void f_%s('%a):])[0]; print(fi)
for v in V:
  v=v.replace('X',a)
  for q in ('new Cm_X(x, y)',):
   for al in (0,1,2):
    y=x.replace(old,v)
    y=re.sub(r'\{ Cm_%s\* n = new Cm_%s; .*?\}'%(a,a),'{ fn_00e3c220(*w, c, new Cm_%s(x, y)); }'%a,y)
    if al==1: y=y.replace('return &alr(MT, 3, 44);','return alp(MT, 3, 44);').replace('struct Bm_%s {'%a,'static inline ND_%s* alp(MM_%s* m, int k, int c) { FL_%s* q = &m->f[k]; ND_%s* r = q->h; if (r) { q->n--; q->h = r->nx; } else r = (ND_%s*)fn_00c8e418(m, k, c); return r; } struct Bm_%s {'%((a,)*6),1)
    if al==2: y=y.replace('return &alr(MT, 3, 44);','ND_%s* z = &alr(MT, 3, 44); return z;'%a)
    J.append((y,(v[:90],al)))
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
