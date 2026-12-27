from pos import *
V=[];N=[]
j=base.index('\nvoid *fn_00b9e8e8(mspace msp, size_t bytes) {\n'); h,q=base[:j],base[j:]
C='sys_alloc(ms, nb)'; assert C in q
for a in (C,'sys_alloc((mstate)msp, nb)','sys_alloc(msp, nb)'):
  for g in ('(mstate)(int)m == mparams.gm','m == mparams.gm','mparams.gm == m'):
    V.append(h.replace('(mstate)(int)m == mparams.gm',g)+q.replace(C,a)); N.append((a,g))
j2=h.index('static void *sys_alloc(')
for g in ('(void *)m == mparams.gm','(char *)m == (char *)mparams.gm','&m->smallmap == &mparams.gm->smallmap','!(m != mparams.gm)','(m == mparams.gm) != 0','(m - mparams.gm) == 0','(long long)(int)m == (long long)(int)mparams.gm'):
    V.append(h[:j2]+h[j2:].replace('(mstate)(int)m == mparams.gm',g)+q); N.append(('',g))
for i,p,s,b in sorted(ev(V,pads=(126,)),key=lambda x:x[2]): print(s,p,b,N[i])
