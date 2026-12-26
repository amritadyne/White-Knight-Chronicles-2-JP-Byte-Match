import nv5; from nv5 import *
F.clear()
z=z.replace('struct Pl {','static inline void lk1(Nd* q, Nd* p, u32 x) { q->x28 = x; q->p32 = p; if (p) p->n36 = q; }\nstatic inline void lk2(Nd* p, Nd* q, u32 x) { q->x28 = x; q->p32 = p; if (p) p->n36 = q; }\nstruct Pl {')
A=['Nd* q = n->n36; Nd* p = n->p32; ','Nd* p = n->p32; Nd* q = n->n36; ']
X=['','u32 x = n->x28; ']
W=['q->x28 = X; q->p32 = p; if (p) p->n36 = q; w12 = q; ','q->x28 = X; q->p32 = p; if (p) { p->n36 = q; } w12 = q; ','lk1(q, p, X); w12 = q; ','lk1(n->n36, n->p32, n->x28); w12 = n->n36; ','q->x28 = X; q->p32 = p; if (p) p->n36 = q; w12 = q; ']
for a in A:
 for x in X:
  for pos in range(3):
   for w in W[:1]+W[2:4]:
    cnt=UL[0]
    loc=a+x; w_=w.replace('X','x' if x else 'n->x28') if 'n->x28' not in w else w
    s_=[loc+cnt+w_,cnt+loc+w_,cnt.split('a164')[0]+loc+'a164'+cnt.split('a164')[1]+w_][pos]
    for rm in (RM,RM.replace('ul(n)','ul(n)')):
     zz=z.replace('UL',s_).replace('RM',rm)
     C('00b8a050','P2Plb',zz+'void f(Pl* p, bool a) { u32 tag = *fn_00b79444(gc, p->u23); %s}'%(lw if 0 else 'Nd* pv = 0; Nd* n = p->h; while (n) { Nd* nx = n->nx; if (%s) p->rm(pv, n, nx); else pv = n; n = nx; } '%CO[0]))
     break
if __name__=='__main__': r=par('00b8a050',F['00b8a050'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
