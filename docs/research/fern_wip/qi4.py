import qi3b,re
from qi3b import *
from itertools import permutations,product
P=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in permutations('abcde')]
o1['V']=P; o1['W']=P
o1['VT']=['%s a; %s b; %s c;'%p for p in product(['void*','u32','int'],repeat=3)]
o1['VE']=['u32 e;','int e;','void* e;']
st=['o->ty = 11;','cp(&o2->nm, &h2->nm);','o->st = 1;','o2->v.set(&v);','@h->a160 = h2;']
o1['L']=[]
for p in permutations(st):
  for x in ('o','o2'):
    for q in ('%s o->a184 = off; o->a112 = off;','%s o->a112 = off; o->a184 = off;'): o1['L'].append((q%' '.join(p)).replace('@h',x))
o1['L'].sort(key=lambda x:x!='o->ty = 11; cp(&o2->nm, &h2->nm); o2->v.set(&v); o2->a160 = h2; o->st = 1; o->a184 = off; o->a112 = off;')
if __name__=='__main__': desc(a,o1,qi3b.g,105,seed=int(sys.argv[2]))
