from pk9 import *
import bat,time
V11,opt['V']=opt['V'][11],[opt['V'][11]]
opt['D']+=['const u32 s = (u32)n->s; d->h = n->h; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r;']
opt['L']=perms(['o->ty = 11;','cp(&o->nm, &h->nm);','o->st = 1;','o->v.set(&v);','o->a160 = h;','o->a184 = off;','o->a112 = off;'],230)+[x.replace('o->a184 = off; o->a112','o->a112') .replace('o->a112 = off;','o->a184 = o->a112 = off;') for x in perms(['o->ty = 11;','cp(&o->nm, &h->nm);','o->st = 1;','o->v.set(&v);','o->a160 = h;','o->a184 = off; o->a112 = off;'],60)]
if __name__=='__main__': desc(a,opt,gen,88)
