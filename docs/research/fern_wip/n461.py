import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w64.cpp').read(); b=b[:b.index('void M6::op')]
b=b.replace('struct M6 {','extern "C" void fn_01057864(M3*, const M3*, const M3*);\nstruct M6 {').replace('c0, c1, c2;','c0, c1, c2; void mul(const M3& a, const M3& b) { fn_01057864(this, &a, &b); }').replace('void op(const M6& o);','void op(const M6& a, const M6& b);')
b=b.replace('.sub(o.','.add(o.').replace('inline void sub(const M3','inline void add(const M3')
Bs=[]
for lp in ('for (int i = 0; i < 2; ++i) { M3 t; ','M3 t; for (int i = 0; i < 2; ++i) { ','for (int i = 0; i < 2; i++) { M3 t; '):
  Bs.append(lp+'t.mul(a.m[i][0], b.m[0][0]); m[i][0].mul(a.m[i][1], b.m[1][0]); m[i][0].add(t); t.mul(a.m[i][0], b.m[0][1]); m[i][1].mul(a.m[i][1], b.m[1][1]); m[i][1].add(t); }')
  Bs.append(lp+'for (int j = 0; j < 2; ++j) { t.mul(a.m[i][0], b.m[0][j]); m[i][j].mul(a.m[i][1], b.m[1][j]); m[i][j].add(t); } }')
J=[((b+'void M6::op(const M6& a, const M6& b) { %s }\n'%x).replace("typedef vector","struct M3; extern \"C\" void fn_01057864(M3*, const M3*, const M3*);\ntypedef vector",1),str(i)) for i,x in enumerate(Bs)]
if __name__=='__main__':
  r=run('01021b84','_ZN2M62opERKS_S1_',J,['-O3','-fno-strict-aliasing','-fno-exceptions']); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r]); open(S+'/w65.cpp','w').write(J[r[0][2]][0])
