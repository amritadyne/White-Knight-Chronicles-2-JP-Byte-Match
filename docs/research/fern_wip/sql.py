import pickle,sys,collections
T,R,res=pickle.load(open('/tmp/claude-0/s/551377546439/scratchpad/sqc.pkl','rb'))
C=collections.defaultdict(lambda:[0,0,0,0])
for (n,f),v in res.items():
    c=C[n]; c[0]+=1; c[1]+=v[0]==1; c[2]+=v[1]; c[3]+=v[1]*(v[0]==1)
for n,c in C.items(): print(n,*c)
L=[(k,v) for k,v in res.items() if v[0]<1]; L.sort(key=lambda x:-x[1][1])
for k,v in L[:int(sys.argv[1])]: print(k[0][2:],k[1][:44],round(v[0],2),v[1],*v[3],*['%08x'%a for a in v[2][:1]])
