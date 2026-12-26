import pl2
from pl2 import *
import itertools
F.clear(); random.seed(12)
c0={k:v[0] for k,v in opt.items()}; L=[]
A_=[' '.join('%s = p->%s;'%(x,x) for x in ('a',)+q) for q in itertools.permutations('bcde')]
Ws=[' '.join('%s = o.%s;'%(x,x) for x in q) for q in itertools.permutations('abcde')]
for i in range(420):
    c=dict(c0); c['V']=random.choice(A_); c['W']=Ws[0] if i%3==0 else random.choice(Ws); c['L']=opt['L'][0] if i%2 else random.choice(opt['L'][1:]); L.append(gen(c))
add(a,L)
if __name__=='__main__':
    r,o=bat.sweep_(a,[x+'\n// as ._Z1f 0' for x in dict.fromkeys(L)],1500); L=list(dict.fromkeys(L)); open('build/try/fx1_00ad29c0.cpp','w').write(L[o[0]]); print(re.search(r'void set\(const V\* p\) \{.*?\}',L[o[0]])[0],re.search(r' V\(const V& o\) \{.*?\}',L[o[0]])[0],L[o[0]][-420:])
