from nv6 import *
Z0=z
def gen(g):
    rc=g.rc
    hv=rc([0,1,2,3])
    loc=['Nd* p = n->p32; ','Nd* q = n->n36; ']
    X='n->x28'
    if hv&1: loc.append(rc(['u32 x = n->x28; ','int x = n->x28; '])); X='x'
    g.sh(loc); loc=''.join(loc)
    cs=['c--; ','s -= n->sz; ',rc(['a36[i]--; ','a36[i] -= 1; ']),'a164[i] -= n->sz; ']; g.sh(cs)
    sv=['q->x28 = %s; '%X,'q->p32 = p; ']; g.sh(sv)
    lk=''.join(sv)
    k=rc([0,0,1,2])
    lk={0:lk+'if (p) p->n36 = q; ',1:'if (p) p->n36 = q; '+lk,2:sv[0]+'if (p) p->n36 = q; '+sv[1]}[k]
    w=rc(['w12 = q; ']); 
    w2=rc([0,0,1])
    lk=lk+w if not w2 else w+lk
    items=[loc]+cs+[lk]
    o=rc([0,1,2,3,4])
    body=loc+''.join(cs)+lk if o==0 else ''.join(cs[:1])+loc+''.join(cs[1:])+lk if o==1 else ''.join(cs[:2])+loc+''.join(cs[2:])+lk if o==2 else ''.join(cs[:3])+loc+cs[3]+lk if o==3 else ''.join(cs)+loc+lk
    a=rc([0,1,2,3])
    pre=''
    if a==1: pre='u32 z = n->sz; '; body=body.replace('n->sz','z')
    if a==2: pre='int k = i; '; body=body.replace('[i]','[k]')
    if a==3: body=body.replace('a36[i]','*(&a36[0] + i)')
    body=pre+body
    zz=Z0.replace('RM',rc([RM,RM,RM.replace('if (pv) pv->nx = nx; if (h == n) h = nx; ul(n);','if (pv) pv->nx = nx; if (n == h) h = nx; ul(n);')]))
    f=rc([0,1])
    if f: # free function
        zz=zz.replace('inline void ul(Nd* n) { UL }','inline void dc(Nd* n) { %s } inline void lk(Nd* n) { %s } inline void ul(Nd* n) { dc(n); lk(n); }'%(pre+''.join(cs) if a!=1 else pre+''.join(cs).replace('n->sz','z'),loc+lk)).replace('[k]','[i]')
        if a==2: zz=zz.replace('int k = i; ','')
    zz=zz.replace('UL',body)
    co=rc(CO)
    lp=rc(['Nd* pv = 0; Nd* n = p->h; while (n) { Nd* nx = n->nx; if (%s) p->rm(pv, n, nx); else pv = n; n = nx; } ','Nd* n = p->h; Nd* pv = 0; while (n) { Nd* nx = n->nx; if (%s) p->rm(pv, n, nx); else pv = n; n = nx; } ','Nd* pv = 0; Nd* nx; for (Nd* n = p->h; n; n = nx) { nx = n->nx; if (%s) p->rm(pv, n, nx); else pv = n; } '])%co
    ar=rc(['bool a'])
    hd=rc(['u32 tag = *fn_00b79444(gc, p->u23); ','u32* tp = fn_00b79444(gc, p->u23); u32 tag = *tp; ','u8 id = p->u23; u32 tag = *fn_00b79444(gc, id); '])
    if rc([0,1]): zz=zz.replace('extern void* gc','extern void* const gc')
    if rc([0,0,1]): zz=zz.replace('u32* fn_00b79444(void*, u8)','u32* fn_00b79444(void*, u32)')
    m=rc([0,1])
    if m: return zz.replace('inline void ul','void pg(bool a); inline void ul',1).replace('inline void dc','void pg(bool a); inline void dc',1).replace('void pg(bool a); void pg(bool a);','void pg(bool a);').replace('void pg(bool a); inline void dc','inline void dc')+'inline void Pl::pg(bool a) { Pl* p = this; %s%s}\nvoid f(Pl* p, bool a) { p->pg(a); }'%(hd,lp) if zz.count('inline void dc')==0 else zz+'void f(Pl* p, bool a) { %s%s}'%(hd,lp)
    return zz+'void f(Pl* p, %s) { %s%s}'%(ar,hd,lp)
