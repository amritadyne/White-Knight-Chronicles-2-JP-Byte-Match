import sys
from qj3 import *
zz=['bool z = isf(&@3->r.ty) && @4->a128 == 0;','bool z = isz(@3);']
A,B,C=(A,Bz,Cz)
W+=[w.replace('A',A).replace('B ',B+' ').replace('C ',C+' ') for w in ('if (!unlikely(c) && !unlikely(z)) { A } else if (unlikely(z)) { B } else { C }','if (!(unlikely(c) || unlikely(z))) { A } else if (unlikely(z)) { B } else { C }','if (likely(!c) && likely(!z)) { A } else if (unlikely(z)) { B } else { C }','if (likely(!c && !z)) { A } else if (unlikely(z)) { B } else { C }','if (!c && !unlikely(z)) { A } else if (!unlikely(z)) { C } else { B }','if (unlikely(z)) { B } else if (c) { C } else { A }','if (unlikely(z)) { B } else if (unlikely(c)) { C } else { A }','if (!c) { if (!unlikely(z)) { A return; } } if (unlikely(z)) { B } else { C }')]
U+=['if (unlikely(c)) { if (@6->st == 10) { Fh* h = @6->a160; if (h) { @KK } } if (@6->st == 11) c = false; } ','if (unlikely(c)) { if (@6->st == 10 && @6->a160) { Fh* h = @6->a160; @KK } if (@6->st == 11) c = false; } ','if (unlikely(c)) { if (@6->st == 10) { Fh* h = @6->a160; if (h != 0) { @KK } } c = @6->st != 11; } ','if (unlikely(c)) { int st = @6->st; if (st == 10) { Fh* h = @6->a160; if (h) { @KK st = @6->st; } } if (st == 11) c = false; } ']
o1['Z']=o1['Z']+[u+w+' }' for u in U for w in W]
base={k:v[0] for k,v in o1.items()}
for k,i in {'V':0,'O':1147,'I':3,'TW':1,'Z':6,'3':1,'8':1,'9':1,'b':1,'d':1}.items(): base[k]=o1[k][i]
o1['ZT']=['bool z','u8 z','u32 z','int z','char z','s8 z']; o1['CT']=['bool c','u8 c','u32 c','int c']; base['ZT']='bool z'; base['CT']='bool c'
_g=g
def g(c):
    x=_g(c); i=x.rindex('void f(T* t'); y=x[i:]
    y=re.sub(r'\b(bool|int|u32|u8) z =',c['ZT']+' =',y); y=re.sub(r'\b(bool|int|u32|u8) c =',c['CT']+' =',y); return x[:i]+y
if __name__=='__main__': rand(a,o1,g,float(sys.argv[1]),['O','I','Z','KK','ZT','CT']+[k for k in '12356789abcde'],base,seed=int(sys.argv[2]))
