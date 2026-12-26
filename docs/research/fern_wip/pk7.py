import pk4
from pk4 import *
G=dict(F); F.clear()
a='00ad29c0'
X0=list(dict.fromkeys(G[a]))
for x in X0:
    k=x.index('o->ty = 11;'); pre=x[:k]
    for en in ('o->ty = 11; cp(&o->nm, &h->nm); o->st = 1; o->v = v; o->a160 = h; o->a184 = off; o->a112 = off;','o->ty = 11; cp(&o->nm, &h->nm); o->v = v; o->a160 = h; o->st = 1; o->a184 = off; o->a112 = off;'):
        y=pre+en+' return fn_00ad2178(t, o); }'
        add(a,y.replace('\nOp* f(','\nstatic inline void cp(Nm* d, const Nm* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const char*)s != 0) r = s; d->s = (const char*)r; d->h = n->h; }\nOp* f('))
F[a]=list(dict.fromkeys(F[a])); print(len(F[a]))
if __name__=='__main__': run(7000)
