import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n650; from n650 import *
LP.clear(); LP.update({'a':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",'d':"for (n = 0; p[n] >= Z && p[n] <= Q; ++n) ;",'e':"for (n = 0; !(p[n] < Z) && p[n] <= Q; ++n) ;",'f':"for (n = 0; !(Z > p[n]) && p[n] <= Q; ++n) ;",'g':"for (n = 0; (u32)Z <= p[n] && p[n] <= Q; ++n) ;",'h':"for (n = 0; p[n] >= Z && Q >= p[n]; ++n) ;"})
for k in '25': PTT.pop(k)
HX=HB.replace(TD,DTX); J=[]
for t,n,sy in gen(HX,'const E'):
  if n[-1]=='1' : continue
  for p in range(560,720,6): J.append((aisr.app(t,(),'',p),n+'_%d'%p))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:12]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
