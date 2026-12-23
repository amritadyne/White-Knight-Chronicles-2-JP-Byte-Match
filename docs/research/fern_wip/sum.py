import pickle,os
r=pickle.load(open(os.environ['S']+'/vl.pkl','rb'))
from collections import Counter
B={}
for (a,k),t in r.items():
    if len(t)==2: continue
    v,x,e=t
    if a not in B or v<B[a][0]: B[a]=(v,k,e)
print(len(B),sum(1 for v in B.values() if v[0]==0),Counter(v[1] for v in B.values() if v[0]==0),'err',sum(1 for v in B.values() if v[0]==9e8))
from common import load_functions; F=load_functions()
n=sorted((v[0],F[a],a,v[1]) for a,v in B.items() if 0<v[0]<9e8)
print('bytes exact',sum(F[a] for a,v in B.items() if v[0]==0))
print(' '.join('%08x/%d:%d'%(a,s,v) for v,s,a,k in n[:60]))
for a,v in [x for x in B.items() if x[1][0]==9e8][:25]: print('%08x'%a,v[2][-160:].replace('\n',' '))
