import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n711 import *; import re
Bo='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILLG '
AS={'0':('p[o]','p[0]'),'1':('p[o]','*p'),'2':('p[o]','fst'),'3':('q[o]','p[0]'),'4':('*(p + o)','p[0]')}
def v(a,E,px,o):
  J=[]
  for n in (0,1,2,3):
   for x in ('u32 o = 0','int o = 0'):
    for lp in ('for (; p[o] != (E)0 && p[o] != p[0]; ++o) ;','while (p[o] != (E)0 && p[o] != p[0]) ++o;','for (; p[o] != p[0] && p[o] != (E)0; ++o) ;','for (; (E)0 != p[o] && p[o] != p[0]; ++o) ;','for (E c; (c = p[o]) != (E)0 && c != p[0]; ++o) ;','for (; p[o] && p[o] != p[0]; ++o) ;','for (; p[o] != (E)0; ++o) if (p[o] == p[0]) break;'):
     for l1 in ('for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;','for (u32 o = 0; p[o]; ++o) if (p[o] == p[0]) nf++;','for (u32 o = 0; p[o] != (E)0; ++o) { E c = p[o]; if (c == p[0]) ++nf; }','for (u32 o = 0; p[o] != (E)0; ++o) nf += p[o] == p[0];'):
      def gf(t):
        for s,d in ((L2,lp),('for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;','{ int k_ = nf + 1; k_++; } '*n+l1),('u32 o = 0, fi = 0;',x+'; u32 fi = 0;')): assert s in t,s; t=t.replace(s,d)
        return t
      t,sy=mk(a,E,px=px,opt=Bo+o,gf=gf); J.append((t,'%d%s|%s|%s'%(n,x[0],lp[:42],l1[30:60])))
  r=run(a,sy,J,['-O2']); 
  for q in r[:5]: print(q)
  open(S+'/lt_%s.cpp'%a,'w').write(J[r[0][2]][0])
v('0104b6ac','char',0,'1\n#define XS_TIDY_CALL\n');v('0102fb0c','u16',1,'1\n')
