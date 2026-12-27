from pos import *
V=[];N=[]
G='if ((mstate)(int)m == mparams.gm)'; i=base.index('static void *sys_alloc('); h,q=base[:i],base[i:]
for g in ('if (m == mparams.gm)','if (mparams.gm == m)','if ((mstate)(int)mparams.gm == m)','if ((mstate)(int)mparams.gm == (mstate)(int)m)','if (mparams.gm == (mstate)(int)m)','if ((void*)m == (void*)mparams.gm)','if ((size_t)m == (size_t)mparams.gm)','if ((int)m - (int)mparams.gm == 0)','if ((mstate)(size_t)m == mparams.gm)','if (m == *(mstate volatile*)&mparams.gm)'): V.append(h+q.replace(G,g)); N.append(g)
W='sp->base != tbase + tsize'; assert q.count(W)==1
for w in ('tbase + tsize != sp->base','sp->base != (char *)((size_t)tbase + tsize)','(size_t)sp->base != (size_t)tbase + tsize','sp->base != &tbase[tsize]','sp->base - tsize != tbase','sp->base != tsize + tbase'): V.append(h+q.replace(W,w)); N.append(w)
V.append(h+q.replace('while (sp != 0 && sp->base != tbase + tsize)','while (sp != 0 && !(sp->base == tbase + tsize))')); N.append('!=')
for i,p,s,b in ev(V): print(s,p,b,N[i])
