import pickle,os,sys
sys.argv=['x']; exec(open(os.environ['S']+'/tf.py').read().split('for w in sys.argv')[0])
fam=pickle.load(open(os.environ['S']+'/fam.pkl','rb')); T={}
for v in fam:
    for n,d,c,k in beam._lifted(v[0])[1]: T[f'{v[0]:08x} {n}']=(v[0],file_text([],k,[(v[0],d,c)]))
r=compile_texts({k:x[1] for k,x in T.items()},{k:P.flags_at(x[0]) for k,x in T.items()})
B={}
for k,x in r.items():
    if isinstance(x,str): continue
    s=beam._score((k,x,T[k][0]))[1]
    if s: a=T[k][0]; B[a]=min(B.get(a,(9e9,)),(s[0],s[2],k[9:]))
R=sorted((B.get(v[0],(9e9,9e9,'-'))[0]/len(v),len(v),FN[v[0]],'%08x'%v[0],B.get(v[0])) for v in fam)
for x in R[:70]: print(x[1],x[2],x[3],x[4])
