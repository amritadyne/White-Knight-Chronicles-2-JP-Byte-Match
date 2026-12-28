from pos import *
F=open(S+'/dl_ffi/dl_mF.c').read()
L1='''            while (sp != 0 && tbase != sp->base + sp->size)
                sp = sp->next;'''
L2='''                while (sp != 0 && sp->base != tbase + tsize)
                    sp = sp->next;'''
assert L1 in F and L2 in F
A1=[L1,'while (sp != 0 && sp->base + sp->size != tbase) sp = sp->next;','while (sp != 0) { if (tbase == sp->base + sp->size) break; sp = sp->next; }','for (; sp != 0 && tbase != sp->base + sp->size; sp = sp->next) ;','while (sp != 0 && tbase != (char *)((size_t)sp->base + sp->size)) sp = sp->next;','while (sp != 0 && tbase != &sp->base[sp->size]) sp = sp->next;','while (sp != 0 && tbase != sp->size + sp->base) sp = sp->next;','while (sp != 0 && !(tbase == sp->base + sp->size)) sp = sp->next;']
A2=[L2,'while (sp != 0 && tbase + tsize != sp->base) sp = sp->next;','while (sp != 0) { if (sp->base == tbase + tsize) break; sp = sp->next; }','while (sp != 0 && sp->base != &tbase[tsize]) sp = sp->next;','while (sp != 0 && sp->base != tsize + tbase) sp = sp->next;','while (sp != 0 && sp->base != (char *)((size_t)tbase + tsize)) sp = sp->next;','while (sp != 0 && (size_t)sp->base != (size_t)tbase + tsize) sp = sp->next;','while (sp != 0 && sp->base - tsize != tbase) sp = sp->next;','while (sp != 0 && (size_t)(sp->base - tbase) != tsize) sp = sp->next;','while (sp != 0 && *(char *volatile *)&sp->base != tbase + tsize) sp = sp->next;','{ char *e; while (sp != 0 && (e = tbase + tsize, sp->base != e)) sp = sp->next; }','{ char *b; while (sp != 0 && (b = sp->base, b != tbase + tsize)) sp = sp->next; }','for (; sp != 0; sp = sp->next) if (sp->base == tbase + tsize) break;']
V=[F.replace(L1,x) for x in A1]+[F.replace(L2,x) for x in A2]; N=[('1',i) for i in range(len(A1))]+[('2',i) for i in range(len(A2))]
R=ev(V,pads=(33,102,70)); import collections; D=collections.defaultdict(list)
for i,p,s,b in R: D[i].append((s,b))
for i in D: print(N[i],D[i])
