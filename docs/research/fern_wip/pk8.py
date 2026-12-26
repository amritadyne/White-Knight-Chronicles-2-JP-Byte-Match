from pk1 import *
F.clear()
a='00ad29c0'
hh=H.replace(re.search(r'struct V \{.*',H)[0],'struct V { u32 a, b, c; u64 d; u32 e; V() {} void set(const V* p) { @V } V(const V& o) { @W } bool eq(const V& y) const { return a == y.a && b == y.b && c == y.c && d == y.d && e == y.e; } }; extern V nv __asm__("lbl_NV");')
hh=hh.replace('struct T;','struct M { u64 z[5]; }; struct T { u8 z[288]; M m; };\nstruct Fh { u32 z[2]; T* t; u32 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };\nextern "C" bool fn_00c5f30c(Fh*); extern "C" void fn_00adfe40(M*); extern "C" void fn_00adfd88(M*);\nstatic inline const s64& mx(const s64& a, const s64& b) { if (@C) return b; return a; }\nstatic inline void cp(Nm* d, const Nm* n) { @D }\n',1)
opt=dict(
 V=['a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;','e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;'],
 W=['a = o.a; b = o.b; c = o.c; d = o.d; e = o.e;','e = o.e; a = o.a; b = o.b; c = o.c; d = o.d;'],
 C=['a < b','unlikely(a < b)'],
 D=['u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;','const char* s = n->s; const char* r = 0; if (*s) r = n->s; d->s = r; d->h = n->h;','u32 s = (u32)n->s; if (*(const char*)s == 0) s = 0; d->s = (const char*)s; d->h = n->h;','Nm k; k.s = 0; k.h = 0; u32 s = (u32)n->s; if (*(const char*)s != 0) k.s = (const char*)s; k.h = n->h; d->s = k.s; d->h = k.h;','u32 s = (u32)n->s; u32 r; if (*(const char*)s == 0) r = 0; else r = s; d->s = (const char*)r; d->h = n->h;'],
 E=['if (unlikely(h->v.eq(nv) || !(h->fl & 2)))','if (h->v.eq(nv) || unlikely(!(h->fl & 2)))','if (unlikely(h->v.eq(nv)) || !(h->fl & 2))','if (!(!h->v.eq(nv) && (h->fl & 2)))'],
 F=['if (off == -1) { off = h->pos; h->pos = n + off; }','if (off == -1) { off = h->pos; h->pos += n; }'],
 S=['if (h->fl & 2) h->sz = mx(h->sz, off + n);'],
 G=['V v(h->v);','V v; v.set(&h->v);'],
 L=['o->ty = 11; cp(&o->nm, &h->nm); o->st = 1; o->v.set(&v); o->a160 = h; o->a184 = off; o->a112 = off;','o->ty = 11; cp(&o->nm, &h->nm); o->v.set(&v); o->a160 = h; o->st = 1; o->a184 = off; o->a112 = off;','o->ty = 11; o->a184 = off; o->a112 = off; o->v.set(&v); o->a160 = h; cp(&o->nm, &h->nm); o->st = 1;'])
T_=hh+'Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; o->a144 = d; o->a192 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); @E return fail(t, o, 0x80010710); if (unlikely(n < 0)) return fail(t, o, 0x80010707); fn_00adfe40(&t->m); @F @G @S h->n++; fn_00adfd88(&t->m); @L return fn_00ad2178(t, o); }'
def gen(c):
    s=T_
    for k,v in c.items(): s=s.replace('@'+k,v)
    return s
import bat
def desc(a,opt,gen,T,seed=1):
    "coordinate descent"
    import time; t0=time.time(); random.seed(seed)
    cur={k:v[0] for k,v in opt.items()}; best=None
    while time.time()-t0<T:
        ch=False
        L=[cur]+[dict(cur,**{k:x}) for k,v in opt.items() for x in v if x!=cur[k]]
        ks=[k for k in opt if len(opt[k])>1]
        for _ in range(60):
            q=random.sample(ks,min(len(ks),random.choice([2,3]))); L.append(dict(cur,**{k:random.choice(opt[k]) for k in q}))
        r,D=bat.score(a,[gen(c)+'\n// as ._Z1f 0' for c in L])
        i=min(range(len(L)),key=lambda j:r[j])
        if best is None or r[i]<best: best=r[i]; cur=L[i]; D0=D[i]; ch=True; print(best,{k:opt[k].index(cur[k]) for k in cur})
        if not ch or best==0: break
    bat.show(a,D0,2600); F.clear(); add(a,gen(cur)); 
    if best==0: run(200)
    else: open('build/try/fx1_%s.cpp'%a,'w').write(gen(cur))
if __name__=='__main__': desc(a,opt,gen,90)
