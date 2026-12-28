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
for o in ('a = x; b = y;','b = y; a = x;'):
  add('struct Da_X { float a, b; Da_X(float x, float y) { %s } }; '%o,'struct Cm_X { u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; Da_X d; Cm_X(float a, float b) : d(a, b) { m_0 = 23; m_16 = 48; } %s }; '%op,fnd='m->d.a = x; m->d.b = y;',lab='sub '+o)
  add('struct Da_X { float a, b; Da_X() {} void s(float x, float y) { %s } }; '%o,'struct Cm_X { u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; Da_X d; Cm_X(float a, float b) { m_0 = 23; m_16 = 48; d.s(a, b); } %s }; '%op,fnd='m->d.a = x; m->d.b = y;',lab='subs '+o)
  add('struct Da_X { float a, b; Da_X(float x, float y) { %s } }; struct Bm_X { u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; Bm_X() { m_0 = 23; m_16 = 48; } };'%o,'struct Cm_X : Bm_X { Da_X d; Cm_X(float a, float b) : d(a, b) { } %s }; '%op,fnd='m->d.a = x; m->d.b = y;',lab='Bsub '+o)
  add('struct Bm_X { u16 m_0; u16 y[7]; u16 m_16; Bm_X() { m_0 = 23; m_16 = 48; } }; struct Da_X { float a, b; Da_X(float x, float y) { %s } }; '%o,'struct Ci_X : Bm_X { u32 zz[3]; }; struct Cm_X : Ci_X, Da_X { Cm_X(float a, float b) : Da_X(a, b) { } %s }; '%op,fnd='m->a = x; m->b = y;',lab='mi '+o)
  add('struct Ds_X { float v[2]; float& operator()(int i) { return v[i]; } }; ','struct Cm_X { u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; Ds_X d; Cm_X(float x, float y) { m_0 = 23; m_16 = 48; %s } %s }; '%(o.replace('a =','d(0) =').replace('b =','d(1) ='),op),fnd='m->d(0) = x; m->d(1) = y;',lab='arr '+o)
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print(R)
