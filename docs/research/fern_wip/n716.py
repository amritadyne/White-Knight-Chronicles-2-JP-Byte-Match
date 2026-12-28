import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *; import n715, dsq
if sys.argv[1]=='e':
  sy=v('0104e458','char',0,'2\n#define XS_TIDY_CALL\n',(0,1,2,3))
else:
  # wide: second compare and an add
  AD2="p[o] == *f"; J=[]
  L={'0':L2,'1':'for (; p[o] != (E)0 && p[0] != p[o]; ++o) ;','2':'while (p[o] != (E)0 && p[o] != p[0]) ++o;','3':'for (; p[o] != (E)0 && p[o] != *p; ++o) ;','4':'for (; p[o] != (E)0 && !(p[o] == p[0]); ++o) ;','5':'for (; p[o] != (E)0; ++o) if (p[o] == p[0]) break;','6':'for (; p[o] != (E)0 && p[o] != (const E&)p[0]; ++o) ;'}
  T_=[('u32 o = 0, fi = 0;','int o = 0; u32 fi = 0;'),('u32 o = 0, fi = 0;','u32 o = 0; int fi = 0;'),('u32 o = 0, fi = 0;','int o = 0, fi = 0;'),('',''),('for (u32 col = 1;','for (int col = 1;')]
  for lk,l in L.items():
   for ti,(s_,d_) in enumerate(T_):
    for n in (0,1,2,3,4):
     for m in (0,1,2,3,4,6):
      def ex(t):
        if s_: assert s_ in t; t=t.replace(s_,d_)
        q='    bool pre = false;\n'; return t.replace(L2,l).replace(q,q+D*n)
      t,sy=n715.base('0102fb0c','u16',1,'1\n',0,m,ex); J.append((t,lk+str(ti)+'_%d%d'%(n,m)))
  r=run('0102fb0c',sy,J,['-O2']); print(r[:8]); open(S+'/lt_0102fb0c.cpp','w').write(J[r[0][2]][0]); b={}
  for s,n,i in r: b.setdefault(n[:2],s)
  print(b)
