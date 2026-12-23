import pickle,os,collections,sys
r=pickle.load(open(os.environ['S']+'/vl.pkl','rb')); B={}
for (a,k),(v,x,e) in r.items():
    if a not in B or v<B[a][0]: B[a]=(v,k)
from common import load_functions
F=load_functions(); print(len(r),len(B),sum(v==0 for v,k in B.values()), max(F[a] for a in B))
print(' '.join('%08x/%d:%s'%(a,F[a],k) for a,(v,k) in sorted(B.items(),key=lambda z:F[z[0]]) if v==0 and F[a]>150))
print(' '.join('%08x/%d:%d:%s'%(a,F[a],v,k) for a,(v,k) in sorted(B.items(),key=lambda z:z[1][0]/F[z[0]]) if 0<v and F[a]>150)[:1800])
