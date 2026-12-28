import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n652; from n652 import *
HX=HB.replace(TD,DTX); J=[]
for k in 'ijklmnop': LP.pop(k)
for t,n,sy in gen(HX,'const E&'):
  if n[-1]=='1' or n[-2]=='1': continue
  for m in '05':
   for p in range(0,900,10): J.append((aisr.app(t.replace(MK0,MKX[m]),(),'',p),n+m+'_%d'%p))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:12]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
