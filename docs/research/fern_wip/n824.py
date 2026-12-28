import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n821 import *
def dc(t,n): return t.replace('typedef char E;','typedef char E;\n'+' '.join('extern int zq%d;'%i for i in range(n)),1)
if __name__=='__main__':
  B={v:wb(OT,gl=G['g1'],f=V[v]) for v in ('0','ac')}
  J=[(dc(B[v],n),v+str(n)) for v in B for n in range(*map(int,sys.argv[1:4]))]
  r=run(AB,YB,J,['-O2']); import collections; print(collections.Counter(x[0] for x in r))
