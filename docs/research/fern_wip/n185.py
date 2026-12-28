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
B0='u16 m_0; u16 y[7]; u16 m_16; u32 zz[3]; float m_32, m_36; '
T1='((Cm_X*)(u32)h)->'
for hd in ('u64 h = (u32)this; ','u64 h = (u64)(u32)this; ','s64 h = (u32)this; ','u32 h = (u32)this; ','Cm_X* h = this; '):
 for c in ('m_0 = 23; m_16 = 48; @m_32 = a; @m_36 = b;','m_0 = 23; m_16 = 48; @m_36 = b; @m_32 = a;','@m_0 = 23; @m_16 = 48; m_32 = a; m_36 = b;'):
  add('','struct Cm_X { '+B0+'Cm_X(float a, float b) { '+hd+c.replace('@',T1)+' } '+op+' }; ',lab=(hd,c))
  add('','struct Cm_X { '+B0+'Cm_X() {} '+op+' }; ',use='Cm_X* n = new Cm_X; '+hd.replace('this','n')+c.replace('@m','#').replace('m_','n->m_').replace('#',T1+'m').replace('= a','= x').replace('= b','= y')+' fn_00e3c220(*w, c, n);',lab=('use',hd,c))
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print(R)
