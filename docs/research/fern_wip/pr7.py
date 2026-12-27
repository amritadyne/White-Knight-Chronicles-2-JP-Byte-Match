import pr5,pr1,pr2,itertools
from pr5 import *
c0={k:v[0] for k,v in o1.items()}
base=g4(c0); i=base.index('s64 y = a->a112;'); H0=base[:i]
# address style of V refs
VR=[('',''),('bool eq(const V& o) const {','bool eq(const V& o) const {')]
dc={'y':'s64 y = a->a112;','x':'s64 x = b->a184;','e':'s64 e = @s;','d':'char* d = a->a144;','s':'char* s = b->a192;','l':'s64 l = a->a128;','n2':'s64 z = b->a168;'}
L=[];T=[]
import random; random.seed(3)
def bod(order,pre,Y,X3,l,es):
    y,x,e=[('y' if 'y' in pre else 'a->a112'),('x' if 'x' in pre else 'b->a184'),('e' if 'e' in pre else 'EE')]
    z='z' if 'n2' in pre else 'b->a168'; E_='%s + %s'%((x,z) if es else (z,x)); ld_='l' if 'l' in pre else 'a->a128'
    s='s' if 's' in pre else 'b->a192'; d='d' if 'd' in pre else 'a->a144'
    st=' '.join(dc[k].replace('@s',E_) for k in order if k in pre)
    if not all(order.index(k)<order.index('e') for k in ('x','n2') if k in pre) and 'e' in pre: return None
    e='e' if 'e' in pre else '(%s)'%E_
    c1=['Y >= X && Y < E','in1(Y, X, E)','!(Y < X) && Y < E'][Y].replace('Y',y).replace('X',x).replace('E',e)
    ee='%s + %s'%((y,ld_) if X3%2 else (ld_,y))
    c2=['Q > X && Q < E','in2(Q, X, E)'][X3//2].replace('E',e).replace('Q',ee).replace('X',x)
    return st+' if (%s) { s64 o = %s - %s; s64 n = mn(%s - o, %s); mc(%s, %s + o, n); a->a128 -= n; a->a112 += n; a->a176 += n; a->a144 = %s + n; } else if (%s) { s64 o = %s - %s; s64 n = %s - o; mc(%s + o, %s, n); a->a128 -= n; a->a176 += n; } return a->a128 == 0; }'%(c1,y,x,z,ld_,d,s,d,c2,x,y,ld_,d,s)
seen=set()
while len(L)<900:
    o=list(dc); random.shuffle(o); pre=set(k for k in o if random.random()<.55)
    b=bod(o,pre,random.randrange(3),random.randrange(4),0,random.randrange(2))
    if b and b not in seen: seen.add(b); L.append(H0+b)
if __name__=='__main__':
    F.clear(); add(a,L); run(1700); print(open('build/try/fx1_00acabd8.cpp').read()[-900:])
