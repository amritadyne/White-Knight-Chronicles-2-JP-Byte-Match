import pickle,os
S=os.environ['S']; n=pickle.load(open(S+'/vl.pkl1','rb')); o=pickle.load(open(S+'/vl.pkl','rb')); A={};B={}
for r,D in ((o,A),(n,B)):
    for (a,k),(v,x,e) in r.items():
        if not e and v<D.get(a,(9e9,))[0]: D[a]=(v,k)
G=sorted((B[a][0],'%08x'%a,A[a][0] if a in A else None,B[a][1]) for a in B if B[a][0]<A.get(a,(9e9,))[0]); H=sorted((B[a][0],'%08x'%a,A[a][0],B[a][1]) for a in B if a in A and B[a][0]>A[a][0])
print('better',len(G),*G[:40]); print('worse',len(H),*H[:12])
