from lv import *
a=0xdee768; ev=events(a); T={}
for l in range(5):
    for i in range(l+1):
        for fl in ('',H.FLAG0): T['00dee768',l,i,fl[:3]]=H.source(o,ev,l,dict(inner=i,flag=fl))
for x in score(T)[:12]: print(x)
open('build/try/refl/zz.cpp','w').write(T['00dee768',1,0,'']+'// as %s 00dee768\n'%H.SYMBOL)
