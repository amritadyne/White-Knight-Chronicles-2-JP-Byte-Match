import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n884 import *
A={}
for d in (G,Y,E2):
  for k,f in d.items(): A.setdefault(k,f)
for k,f in W.items() if isinstance(W,dict) else []: A['W'+k]=f
if __name__=='__main__':
  J=[]
  for k,f in A.items():
    for n in (1,31):
      def g(t):
        t=V['psg'](t) if k!='psg' else t
        t=f(t); 
        return ZN(DP['i'](t))
      try: J.append((hsrc(A1,g,n),'%s/%d'%(k,n)))
      except AssertionError: pass
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r][:60]); open(S+'/w_ns.cpp','w').write(J[r[0][2]][0])
