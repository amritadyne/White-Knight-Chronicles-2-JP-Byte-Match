# fo.py FORM ADDR NEAR...: a form's outputs on a near state, with compile errors
import sys,pickle; sys.path.insert(0,'tools'); from beam import *; import beam
import os
P._worker_init(); beam._W.update(P._W); a=int(sys.argv[2],16); C=[]
for f in sys.argv[3:]:
    x=pickle.load(open(f,'rb')).get(a)
    if x: C.append(x)
s,v=min(C,key=lambda x:x[0]); d,c,k=v[-3:]
beam.ONLY=[sys.argv[1]]; r=beam.moves(d,c,k,a); print(s,len(r))
T={str(i):file_text([],x[3],[(a,x[1],x[2])]) for i,x in enumerate(r)}
R_=compile_texts(T,{t:P.flags_at(a) for t in T})
for t,x in R_.items(): print(t, x[-300:] if isinstance(x,str) else beam._score((t,x,a))[1])
if r: print('\n'.join(r[-1][1])[-600:]); print(r[-1][2][:1500])
if os.environ.get('D'):
    i=int(os.environ['D']); x=r[i]; import pathlib; p='build/try/y/fo.cpp'; open(p,'w').write(file_text([],x[3],[(a,x[1],x[2])])); print('WROTE',p)
