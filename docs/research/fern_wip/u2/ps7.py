src=open(__import__('os').environ['S']+'/u2/ps5.py').read().split('A1=[')[0]; exec(src)
A1=[L1,'while (sp != 0 && tbase != (char *)((size_t)sp->base + sp->size)) sp = sp->next;','while (sp != 0 && tbase != (char *)(sp->size + (size_t)sp->base)) sp = sp->next;','while (sp != 0 && (size_t)tbase != (size_t)sp->base + sp->size) sp = sp->next;']
A2=['while (sp != 0 && sp->base != (char *)(tsize + (size_t)tbase)) sp = sp->next;','while (sp != 0 && (size_t)sp->base != tsize + (size_t)tbase) sp = sp->next;','while (sp != 0 && sp->base != (char *)(tsize + (int)tbase)) sp = sp->next;','while (sp != 0 && sp->base != (char *)((int)tsize + (int)tbase)) sp = sp->next;','while (sp != 0 && sp->base != (char *)((int)tbase + (int)tsize)) sp = sp->next;']
import collections
V=[];N=[]
for i,a in enumerate(A1):
    for j,b in enumerate(A2): V.append(F.replace(L1,a).replace(L2,b)); N.append((i,j))
if __name__=='__main__':
    R=ev(V,pads=(33,102,154)); D=collections.defaultdict(list)
    for i,p,s,b in R: D[i].append((s,b))
    for i in D: print(N[i],D[i])
