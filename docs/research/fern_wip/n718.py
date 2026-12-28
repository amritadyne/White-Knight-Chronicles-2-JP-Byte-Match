import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *
J=[]
Ls={k:L1s[k] for k in '013456abc'}; Ls['p']='for (const E* q = p; *q != (E)0; ++q) if (*q == *p) ++nf;'
Ls['q']='for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) nf = nf + 1;'; Ls['r']='for (u32 o = 0; p[o] != (E)0; o++) if (p[o] == p[0]) nf++;'; Ls['s']='for (u32 o = 0; p[o] != (E)0; ++o) { if (p[o] != p[0]) continue; ++nf; }'; Ls['t']='for (size_t_ o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;'
for l,x in Ls.items():
 for gi,g in enumerate(('u32 nf','int nf','u32 n0','unsigned long nf','const u32 n0','u32& nf')):
  for bi,b in enumerate(('int n = gl(f, l, 0, days);','u32 z = 0; int n = gl(f, l, z, days);','int n; n = gl(f, l, 0, days);','const E* q = days; int n = gl(f, l, 0, q);')):
   if gi==5 and bi!=1: continue
   for m in (0,1,3):
    def gf(t):
      q='  int an = -2;\n'; t=t.replace(F1,('{ ' if l in '56c' else '')+x+(' }' if l in '56c' else '')).replace(q,q+D*m)
      t=t.replace('l, u32 nf,','l, %s,'%g).replace('int n = gl(f, l, 0, days);',b)
      if 'n0' in g: t=t.replace('const E* p) {\n','const E* p) {\n  u32 nf = n0;\n')
      return 'typedef unsigned long size_t_;\n'+EQE+t
    t,sy=mk('0104e458','char',opt=Bo+'2\n#define XS_TIDY_CALL\n',gf=gf); J.append((t,'%s%d%d%d'%(l,gi,bi,m)))
r=run('0104e458',sy,J,['-O2']); print(r[:12]); open(S+'/lt_0104e458.cpp','w').write(J[r[0][2]][0])
