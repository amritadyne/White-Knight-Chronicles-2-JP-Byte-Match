from rf1 import *
import tryd
s=open(S+'/keep/qz_00b2ea18.cpp').read(); V=[];N=[]
o='void f(Sb* b) {'
for pt,ex in (('u64','p'),('Ls*','(Ls*)(u32)p'),('void*','(void*)(u32)p'),('u32','(u32)p')):
 for top in ('u64 p = (u32)b;','const u64 p = (u32)b;','s64 p = (u32)b;','u64 p = (u64)(u32)&b->l;'):
  for t,q,pre in (('Sb* b','P2Sb',''),('u32 a','j','Sb* b = (Sb*)a; '),('u64 a','y','Sb* b = (Sb*)(u32)a; ')):
   tt=top if t!='u64 a' else top.replace('(u32)b','a')
   x=s.replace('fn_00b31fa8(Ls*)','fn_00b31fa8(%s)'%pt).replace(o,'void f(%s) { %s%s'%(t,pre,tt)).replace('fn_00b31fa8(&b->l);','fn_00b31fa8(%s);'%ex).replace('_Z1fP2Sb','_Z1f'+q); V.append(x); N.append((pt,top,t))
# method in class where Ls dtor runs implicitly
D='''struct L2 { u32 z[6]; void* m_24; ~L2() { fn_00b31fa8((Ls*)this); } };'''
for fl in (['-O3'],['-O2']):
 r=tryd.score('00b2ea18',V,fl); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:600]); open(S+'/u2/ea18.cpp','w').write(V[i])
