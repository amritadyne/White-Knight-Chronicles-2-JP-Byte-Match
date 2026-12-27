import os,sys,re,difflib
S=os.environ['S']; os.environ['SRC']=S+'/dl_ffi/dl_mD.c'; sys.argv=['x','/dev/null','1','1','9']
from full import *
import full
A='00b9e8e8'; t=T[A]; base=z
def ev(srcs,pads=(126,2046),pos=(41,547,918,937,938,1508)):
    J=[]
    for i,s in enumerate(srcs):
        for p in pads: J.append((i,p,s+''.join('extern int d%d;'%k for k in range(p))+'\n'))
    def f(c):
        k,(i,p,s)=c; b=comp1((7100000+k,s))[1].get('.fn_'+A)
        if not b: return i,p,9999,[]
        o=bat.norm(bat.parse('\n'.join(b))); bad=[]
        for tag,a,e,k2,l in difflib.SequenceMatcher(None,t,o,autojunk=False).get_opcodes():
            if tag!='equal': bad+=range(a,max(e,a+1))
        return i,p,bat.sc(t,o),[x for x in pos if x in bad]
    with ThreadPoolExecutor(4) as ex: return list(ex.map(f,enumerate(J)))
