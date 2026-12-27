import sys
A=sys.argv[1]
from ql4 import *
from fx import F,add,run
import random
b0={k:v[0] for k,v in o.items()}; L=[]
for T,X,Z,I in product(o['T'][:],['u32 e;','int e;','void* e;','float e;'],o['Z'],o['I'][:3]): L.append(g(dict(b0,T=T,X=X,Z=Z,I=I)))
F.clear(); add('00ad404c',L); sys.argv=sys.argv[:1]; run(100)
