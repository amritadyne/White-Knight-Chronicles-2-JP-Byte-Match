import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n714 import *; import dsq
def base(a,E,px,o,n=0,m=0,extra=lambda x:x):
  def gf(t):
    t=t.replace(F1,D*n+L1s['7']); q='  int an = -2;\n'; return extra(EQE+t.replace(q,q+D*m))
  return mk(a,E,px=px,opt=Bo+o,gf=gf)
if __name__=='__main__':
  t,sy=base('0102fb0c','u16',1,'1\n',0,3); r,J=dsq.go('0102fb0c',t,['-O2'],'nf + 1',r'int gl_0102fb0c\('); open(S+'/lt_0102fb0c.cpp','w').write(J[r[0][2]][0])
  t,sy=base('0104e458','char',0,'2\n#define XS_TIDY_CALL\n'); 
  J=[(t,'o')]
  for A in ('Ii_A f, Ii_A l, const Iob_& io, int& st, Tm* t','Ii_A f, Ii_A l, Iob_& io, int& st, Tm* t'):
   for b in ('int n = gl(f, l, 0, days);','u32 z = 0; int n = gl(f, l, z, days);','int n; n = gl(f, l, 0, days);','const E* q = days; int n = gl(f, l, 0, q);','Ii_A& g = l; int n = gl(f, g, 0, days);'):
    for g in ('u32 nf','int nf','u32 n0'):
     x=t.replace('Ii_A f, Ii_A l, const Iob_& io, int& st, Tm* t'.replace('_A','_0104e458'),A.replace('_A','_0104e458')).replace('int n = gl(f, l, 0, days);',b.replace('_A','_0104e458')).replace('l, u32 nf,','l, %s,'%g)
     if g=='u32 n0': x=x.replace('const E* p) {\n','const E* p) {\n  u32 nf = n0;\n')
     J.append((x,A[25:32]+b[:12]+g))
  r=run('0104e458',sy.replace('0102fb0c','0104e458'),J,['-O2']); print(r[:6]); open(S+'/lt_0104e458.cpp','w').write(J[r[0][2]][0])
