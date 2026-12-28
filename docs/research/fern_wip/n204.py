import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e6c6a8'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
x=re.sub(r'hkTransform\(\) \{\} .*? \}; static inline hkVector4& tr3','}; static inline hkVector4& tr3',x) if 'hkTransform() {}' in x else x
i=x.index('extern "C" void fn_'+a); H=x[:i]; B=x[i:]
l=B.split('\n'); print(l[1]); 
for hd,f in (('u32 h = (u32)&T0;','(*(const hkTransform*)h)'),('const hkTransform* h = &T0;','(*h)'),('const hkTransform& h = T0;','h'),('u64 h = (u32)&T0;','(*(const hkTransform*)(u32)h)'),('const hkVector4* h = T0.c;','H')):
 for m in range(1,32):
  U=['T0.c[%d]'%k for k in (0,1,2,3,3)]
  for b in range(5):
   if m>>b&1: U[b]=(f+'.c[%d]'%(0,1,2,3,3)[b]) if f!='H' else 'h[%d]'%(0,1,2,3,3)[b]
  L=list(l); L[1]='  %s hkTransform& tr = t->tr; tr.c[0] = %s; tr.c[1] = %s; tr.c[2] = %s; tr.c[3] = %s;'%((hd,)+tuple(U[:4]))
  y='\n'.join(L); y=re.sub(r'path\.setSub4\(input\.to, [^;]*;',lambda _:'path.setSub4(input.to, %s);'%U[4],y)
  J.append((H+y,(hd,m)))
sy='fn_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:12])
