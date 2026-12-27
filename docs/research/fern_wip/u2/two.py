import os,sys
S=os.environ['S']; n0=eval(sys.argv[1]); sys.argv=['x','/dev/null','1','1','9']; os.environ['SRC']=S+'/dl_ffi/dl_mC.c'
from full import *
for n in n0:
    print(n,one((n,[29,0,0,0,0,0,n]))[2],end=' ')
    import full
    y=open(S+'/dl_ffi/dl_mD.c').read(); b=comp1((800000+n,y+''.join('extern int d%d;'%k for k in range(n+30))+'\n'))[1]
    print({a[3:]:s for a in FN for s in [bat.sc(T[a],bat.norm(bat.parse('\n'.join(b.get('.fn_'+a,[])))))] if s})
