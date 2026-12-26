from pk8 import *
import pk8
random.seed(9)
def perms(l,n): 
    o=[l]
    for _ in range(n): q=l[:]; random.shuffle(q); o.append(q)
    return [' '.join(x) for x in o]
f='abcde'
opt['V']=['e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;']+perms(['%s = p->%s;'%(x,x) for x in f],24)
opt['W']=perms(['%s = o.%s;'%(x,x) for x in f],24)
opt['L']=perms(['o->ty = 11;','cp(&o->nm, &h->nm);','o->st = 1;','o->v.set(&v);','o->a160 = h;','o->a184 = off;','o->a112 = off;'],40)
if __name__=='__main__': desc(a,opt,gen,85)
