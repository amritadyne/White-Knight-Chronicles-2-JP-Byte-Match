import sys,os; A=sys.argv[1:]; sys.argv=['x']; exec(open(os.environ['S']+'/tf.py').read().split('for w in sys.argv')[0])
T={}
for w in A:
    a=int(w,16)
    for n,d,c,k in beam._lifted(a)[1][:6]:
        for i,x in enumerate(beam._apply(F.piece_copies,d,c,k,a)): T[f'{w} {n}{i}']=(a,file_text([],x[2],[(a,x[0],x[1])]),x[1])
r=compile_texts({k:x[1] for k,x in T.items()},{k:P.flags_at(x[0]) for k,x in T.items()})
for k,x in r.items(): print(k,beam._score((k,x,T[k][0]))[1] if not isinstance(x,str) else (x[:300],T[k][2][-700:]))
import pickle
ex={}
for k,x in r.items():
    if not isinstance(x,str) and beam._score((k,x,T[k][0]))[1][1]:
        w,n=k.split(' '); a=int(w,16)
        for nn,d,c,kk in beam._lifted(a)[1][:6]:
            for i,y in enumerate(beam._apply(F.piece_copies,d,c,kk,a)):
                if f'{nn}{i}'==n: ex.setdefault(a,y)
pickle.dump(ex,open(os.environ['S']+'/pcx.pkl','wb')); print(len(ex))
