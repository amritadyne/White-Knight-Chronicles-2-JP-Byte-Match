import os,sys,re,difflib,collections
S=os.environ['S']; L=[]
for k in range(3):
    for l in open(S+'/fx%d.txt'%k):
        s,q,D=l.rstrip('\n').split('\t'); D=eval(D); L.append((D.get('9e8e8',0),eval(q)))
L.sort(); os.environ['SRC']=S+'/dl_ffi/dl_mE.c'; sys.argv=['x','/dev/null','1','1','9']
from full import *
A='00b9e8e8'; t=T[A]; C=collections.Counter(); H=[]
def f(c):
    k,(s,q)=c; b=comp1((7000000+k,mk(q)))[1]; return bat.norm(bat.parse('\n'.join(b['.fn_'+A])))
with ThreadPoolExecutor(3) as ex: R=list(ex.map(f,enumerate(L[:16])))
for o in R:
    for tag,i,j,k,l in difflib.SequenceMatcher(None,t,o,autojunk=False).get_opcodes():
        if tag!='equal':
            for x in range(i,max(j,i+1)): C[x]+=1
print([(s,q) for s,q in L[:16]])
for x,n in sorted(C.items()):
    if n>=14: print(x,n,t[x])
