import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
O=['-O2']
a='00a81994'; s=rd('sg_00a81b10').replace('00a81b10',a); i=s.index('void f_%s('%a); H=s[:i]; J=[]
A=lambda s:s.replace('_X','_'+a)
lp='for (u32 m = n; m; m--) for (u32 i = 0; i < m; i++) stub_00a81860(t, &b[i], &b[i + 1], &b[i]); *o = b[0]; }\n'
for al in ('(n + 1) * 16','(n + 1) * sizeof(V_X)'):
 for bb in ('u32 q; for (q = 0; q < n; q++) b[q] = p[q]; *(V_X*)((char*)b + q * 16) = p[0];','u32 q; for (q = 0; q < n; q++) b[q] = p[q]; cp(b + q, p);','u32 q = 0; while (q < n) { b[q] = p[q]; q++; } b[q] = p[0];','u32 q = 0; for (; q < n; ++q) b[q] = p[q]; const V_X* z = p; b[q] = *z;','u32 q; for (q = 0; q < n; q++) { b[q] = p[q]; } b[q] = p[q - n];','u32 q; for (q = 0; q < n; q++) { b[q] = p[q]; } { const u32 j = q; b[j] = p[0]; }','u32 q; for (q = 0; q < n; q++) { b[q].x = p[q].x; } b[q] = p[0];','int q; for (q = 0; q < (int)n; q++) b[q] = p[q]; b[q] = p[0];','u32 q; for (q = 0; q < n; q++) cp(&b[q], &p[q]); cp(&b[q], &p[0]);','u32 q; for (q = 0; q < n; q++) cp(&b[q], &p[q]); cp(&b[q], p);','u32 q; for (q = 0; q < n; q++) b[q] = p[q]; if (q == n) b[q] = p[0];'):
   J.append((A(H+'static inline void cp(V_X* d, const V_X* s) { *d = *s; }\nvoid f_X(void* t, V_X* p, u32 n, V_X* o) { V_X* b = (V_X*)__builtin_alloca(%s); %s %s'%(al,bb,lp)),(al,bb)))
sy='_Z10f_%sPvP10V_%sjS1_'%(a,a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print([(r[0],J[r[2]][1]) for r in R][:20])
