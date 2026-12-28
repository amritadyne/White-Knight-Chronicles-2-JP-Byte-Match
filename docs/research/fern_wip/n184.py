import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e51ef4'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('struct Bm_'+a) if 'struct Bm_'+a in x else x.index('struct Cm_'+a); j=x.index('extern "C" Cm_%s*'%a)
op='static void* operator new(unsigned int) { return &alr(MT, 3, 44); }'
def add(pre,body,use='fn_00e3c220(*w, c, new Cm_X(x, y));',fnd='m->m_32 = x; m->m_36 = y;',lab=''):
  y=x[:i]+(pre+body).replace('X',a)+x[j:]
  k=y.index('void f_%s('%a); f=y[k:]
  f=re.sub(r'if \(m\) \{[^}]*\}',lambda _:'if (m) { %s }'%fnd,f); f=re.sub(r'else \{[^}]*\}',lambda _:'else { %s }'%use.replace('X',a),f,count=1)
  J.append((y[:k]+f,lab))
H='struct F1_X { float v; F1_X() {} F1_X(float x) : v(x) {} void s(float x) { v = x; } F1_X& operator=(float x) { v = x; return *this; } }; static inline void sf(float& d, float v) { d = v; } static inline void sp(float* d, float v) { *d = v; } '
B0='u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; '
for t in ('F1_X','float'):
 for c in (['m_0 = 23; m_16 = 48; m_32 = a; m_36 = b;','m_0 = 23; m_16 = 48; m_32.s(a); m_36.s(b);','m_0 = 23; m_16 = 48; m_36.s(b); m_32.s(a);'] if t!='float' else ['m_0 = 23; m_16 = 48; sf(m_32, a); sf(m_36, b);','m_0 = 23; m_16 = 48; sp(&m_32, a); sp(&m_36, b);','sf(m_32, a); sf(m_36, b); m_0 = 23; m_16 = 48;','m_0 = 23; m_16 = 48; sf(m_36, b); sf(m_32, a);']):
  add(H,'struct Cm_X { '+B0+t+' m_32, m_36; Cm_X(float a, float b) { '+c+' } '+op+' }; ',lab=(t,c))
add(H,'struct Cm_X { '+B0+'F1_X m_32, m_36; Cm_X(float a, float b) : m_32(a), m_36(b) { m_0 = 23; m_16 = 48; } '+op+' }; ',lab='mi')
add(H,'struct Bm_X { u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; Bm_X() { m_0 = 23; m_16 = 48; } }; struct Cm_X : Bm_X { F1_X m_32, m_36; Cm_X(float a, float b) : m_32(a), m_36(b) { } '+op+' }; ',lab='mib')
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print(R)
