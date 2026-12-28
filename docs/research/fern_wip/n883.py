import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n882 import *
def c2(*k):
  h=H
  for x in k: h=HV[x](h)
  n='_'.join(k); open(S+'/hv/'+n+'.h','w').write(h); return n
if __name__=='__main__':
  a1=c2('a','my1'); a13=c2('a','my1','my3')
  J=[(hsrc(k,lambda t:spl(m)(Y[y](V[s](t))),n),'%s/%d%s%s/%d'%(k,m,y,s,n)) for k in (a1,a13) for m in (1,3) for y in ('0','c1') for s in ('psg','0') for n in range(1,62,10)]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r[:40]]); s=J[r[0][2]][0]; open(S+'/ng_%s.cpp'%AP,'w').write(s)
