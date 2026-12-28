import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d820e0'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.rindex('int j = 0;'); j=x.index('t->m = m;'); 
for b in ('int j = 0; for (int i = 0; i < t->p.n; i++) { int q; for (q = 0; q < t->p[i].n; q++) { C(k[j + q]) } j += q; } ','int j = 0; for (int i = 0; i < t->p.n; i++) { int q; for (q = 0; q < t->p[i].n; q++) { C(k[j + q]) } j = q + j; } ','int j = 0; for (int i = 0; i < t->p.n; i++) { int q = 0; for (; q < t->p[i].n; q++) { C(k[q + j]) } j = j + q; } ','int j = 0; for (int i = 0; i < t->p.n; i++) for (int q = 0; q < t->p[i].n; q++, j++) { C(k[j]) } ','int j = 0; for (int i = 0; i < t->p.n; i++) for (int q = 0; q < t->p[i].n; q++) { C(k[j]) ++j; } ','int j = 0; for (int i = 0; i < t->p.n; i++) for (int q = 0; q < t->p[i].n; ++j, ++q) { C(k[j]) } ','int j = 0; for (int i = 0; i < t->p.n; i++) for (int q = 0; q < t->p[i].n; q++) { u16& z = k[j]; j++; C(z) } '):
 for st in ('if (fn_00da39f8((i << (32 - t->bits)) | q, s, f, &%s) == 1) r = 1;',):
  J.append((x[:i]+b.replace('C(',"C(").replace('C(k[j + q])',st%'k[j + q]').replace('C(k[q + j])',st%'k[q + j]').replace('C(k[j])',st%'k[j]').replace('C(z)',st%'z')+x[j:],b))
sy='_Z10f_%sP10T_%sPvi'%(a,a)
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R])
