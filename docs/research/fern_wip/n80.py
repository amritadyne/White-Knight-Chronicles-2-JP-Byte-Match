import os,itertools,swd,bat,re
from multiprocessing.pool import ThreadPool
S=os.environ['S']; T=bat.target('00bea250'); T0=bat.target('00bea0d8'); J=[]
W='#include "wkc2.h"\n#include <stddef.h>\nextern "C" void fn_00085244(void*);\n'.replace('#include <stddef.h>\n','')
def st(o,p=''): return ' '.join('%s%s = 0;'%(p,'xyzw'[i]) for i in o)
for o1 in ((1,2,3,0),(0,1,2,3),(1,0,2,3)):
  for o2 in ((1,0,2,3),(0,1,2,3),(1,2,3,0)):
    for hf in range(6):
      for mem in (0,1):
        for eh in ('-fno-exceptions','-fexceptions'):
          Vd='struct V { int x, y, z, w; void rst() { %s } void clr() { %s } '%(st(o2),st(o1))
          if hf==0: Vd+='~V() { clr(); u32 h = (u32)this; ((V*)h)->rst(); } };'
          if hf==1: Vd+='static void r2(u32 h) { ((V*)h)->rst(); } ~V() { clr(); r2((u32)this); } };'
          if hf==2: Vd+='~V() { clr(); unsigned long long h = (u32)this; ((V*)(u32)h)->rst(); } };'
          if hf==3: Vd+='~V() { clr(); rst(); } };'
          if hf==4: Vd+='static void r2(V* v) { v->rst(); } ~V() { clr(); r2((V*)(u32)this); } };'
          if hf==5: Vd+='};\nstruct Vi : V { ~Vi() { clr(); } };'.replace('};\nstruct Vi : V {','~V() { rst(); } };\nstruct Vi : V {')
          t='Vi' if hf==5 else 'V'
          m='%s m[6];'%t if mem else '%s a, b, c, d, e, f;'%t
          x=W+Vd+'\nstruct Bs { virtual ~Bs() { fn_00085244(this); } static void operator delete(void* p) { fn_00085244(p); } };\nstruct Cl : Bs { u32 q[9]; %s virtual ~Cl(); };\nCl::~Cl() { }\n'%m
          J.append((x,(o1,o2,hf,mem,eh)))
def g(t):
    k,(x,n)=t; q=swd.compf('_ZN2ClD1Ev',k,x,['-O2',n[-1]]); return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
if __name__=='__main__':
    R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
    for d in range(6): print(d,[r[:2] for r in R if r[1][2]==d][:1])
    open(S+'/bea.cpp','w').write(J[R[0][2]][0])
