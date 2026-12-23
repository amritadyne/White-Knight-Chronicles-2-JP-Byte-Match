# nf.py OUT.pkl NEARS FORMS(comma,space levels) ADDR...|all : forms applied to saved near states
import sys,pickle; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from near import *
P._worker_init(); beam._W.update(P._W); C={}
for f in sys.argv[2].split(','):
    for a,x in pickle.load(open(f,'rb')).items():
        if a not in C or x[0]<C[a][0]: C[a]=x
lv=[l.split(',') for l in sys.argv[3].split()]; w={}
for A in sys.argv[4:]:
    a=int(A,16)
    if a not in C: print(A,'no state'); continue
    s,v=C[a]; v=v if len(v)>3 else ('',*v); r=one((a,(s,v),lv)); x=r[2]; print(A,s,'->',x[0],x[1] if isinstance(x[1],str) else '')
    if x[0]==0: w[a]=tuple(x[-3:])
pickle.dump(w,open(sys.argv[1],'wb')); print(len(w))
