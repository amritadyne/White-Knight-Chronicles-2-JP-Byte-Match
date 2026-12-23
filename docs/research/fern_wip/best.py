import pickle,os,sys
r=pickle.load(open(os.environ['S']+'/'+(sys.argv[2] if len(sys.argv)>2 else 'vl.pkl1'),'rb')); B={}
for (a,k),(v,x,e) in r.items():
    if a not in B or v<B[a][0]: B[a]=(v,k)
from common import load_functions
F=load_functions(); n=int(sys.argv[1]) if len(sys.argv)>1 else 60
print(' '.join('%08x/%d:%d:%s'%(a,F[a],v,k) for a,(v,k) in sorted(B.items(),key=lambda z:z[1][0])[:n]))
