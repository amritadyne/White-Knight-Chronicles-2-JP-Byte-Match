import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n711 import *
Bo='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILLG '
F1='for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;'
L1s={'0':F1,'1':F1.replace('p[o] == p[0]','p[0] == p[o]'),'2':F1.replace('p[o] == p[0]','eqe(p[o], p[0])'),'3':F1.replace('p[o] == p[0]','!(p[o] != p[0])'),
'4':'for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == *p) ++nf;','5':'const E& f0 = p[0]; '+F1.replace('p[0]','f0'),'6':'const E& f0 = p[0]; '+F1.replace('p[o] == p[0]','f0 == p[o]'),'7':F1.replace('u32 o','int o'),'8':'for (u32 o = 0; !eqe(p[o], (E)0); ++o) if (eqe(p[o], p[0])) ++nf;','9':'for (const E* q = p; *q != (E)0; ++q) if (*q == p[0]) ++nf;','a':'for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) { ++nf; }','b':'for (u32 o = 0; p[o] != (E)0; ++o) nf = p[o] == p[0] ? nf + 1 : nf;','c':'u32 o = 0; while (p[o] != (E)0) { if (p[o] == p[0]) ++nf; ++o; }'}
D='{ int k_ = nf + 1; k_++; } '
def v(a,E,px,o,ns=(0,1,2,3,4,6)):
  J=[]
  for k,l in L1s.items():
   for n in ns:
    for m in ns:
     for w in 'ab':
      if m==0 and w=='b': continue
      def gf(t):
        assert F1 in t; t=t.replace(F1,('{ ' if k in '56c' else '')+D*n+l+(' }' if k in '56c' else ''))
        q={'a':'  int an = -2;\n','b':'    bool pre = false;\n'}[w]; assert q in t; return EQE+t.replace(q,q+D*m)
      t,sy=mk(a,E,px=px,opt=Bo+o,gf=gf); J.append((t,k+str(n)+w+str(m)))
  r=run(a,sy,J,['-O2']); print(r[:8]); b={}
  for s,n,i in r: b.setdefault(n[0],s)
  print(b); open(S+'/lt_%s.cpp'%a,'w').write(J[r[0][2]][0]); return sy
if __name__=='__main__':
  v('0104b6ac','char',0,'1\n#define XS_TIDY_CALL\n'); v('0102fb0c','u16',1,'1\n')
