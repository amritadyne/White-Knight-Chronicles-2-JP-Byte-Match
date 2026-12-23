import sys,os,struct; from beam import *
o=Original(); FN=load_functions()
W={'orig':o,'functions':FN,'arity':L.arity_finder(o,FN)}; import beam; beam._W.update(W); T={}
for w in sys.argv[1:]:
    a=int(w,16); ad,v=beam._lifted(a)
    for n,d,c,k in v: T[f'{w} {n}']=(a,file_text([],k,[(a,d,c)]))
r=compile_texts({k:x[1] for k,x in T.items()},{k:P.flags_at(x[0]) for k,x in T.items()})
for k,x in r.items():
    s=beam._score((k,x,T[k][0]))[1] if not isinstance(x,str) else x[:80]; print(k,s)
