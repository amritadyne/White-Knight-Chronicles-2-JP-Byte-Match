import sys,os,itertools,re,random
import ni5; from ni5 import *
s=ni5.P[816]; e=re.search(r'const u32 v_f = (.*?);',s).group(1); print(e)
F.clear()
from mam import main
z=s.replace(e,'EXPR')
P=[]
G1=['((t->loc + 1) | 8)','(u8)((t->loc + 1) | 8)','(int)((t->loc + 1) | 8)','(8 | (t->loc + 1))','lo','(lo | 8)','(u32)((t->loc + 1) | 8)','(u32)((u8)(t->loc + 1) | 8)','((u32)(t->loc + 1) | 8)','(u32)((u32)(t->loc + 1) | 8)','bo(t->loc + 1)','bp(t->loc + 1)']
F_=['(t->fmt << 8)','(u32)(t->fmt << 8)','((u32)t->fmt << 8)']
R=['((t->cube << 2) | (t->dim << 4) | (t->mip << 16))','(u32)((t->cube << 2) | (t->dim << 4) | (t->mip << 16))','(((u32)t->cube << 2) | ((u32)t->dim << 4) | ((u32)t->mip << 16))','(u32)((u32)((t->cube << 2) | (t->dim << 4)) | (t->mip << 16))','((u32)((t->cube << 2) | (t->dim << 4)) | (u32)(t->mip << 16))','r2']
for g in G1:
 for f in F_:
  for r in R:
   for sh in ('(%s | %s) | %s'%(g,f,r),'(u32)(%s | %s) | %s'%(g,f,r),'(int)(%s | %s) | %s'%(g,f,r),'%s | (%s | %s)'%(r,g,f),'%s | (u32)(%s | %s)'%(r,g,f)):
    pre=''
    if 'lo' in g.split('->')[0] and '->' not in g: pre='u32 lo = t->loc + 1%s; '%('' if '8' in g else ' | 8')
    if r=='r2': pre+='u32 r2 = (t->cube << 2) | (t->dim << 4) | (t->mip << 16); '
    t=z.replace('const u32 v_f = EXPR',pre+'const u32 v_f = '+sh)
    if 'b' in g and 'bo(' in g or 'bp(' in g: t=t.replace('static inline void ST(','static inline u32 bo(u32 l) { return l | 8; }\nstatic inline u32 bp(int l) { return l | 8; }\nstatic inline void ST(')
    P.append(t)
C('00b82aa4','v',*P)
if __name__=='__main__': main()
