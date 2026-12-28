import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e6c6a8'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
x=x.replace('hkTransform& tr = t->tr;','@@',1); i=x.index('@@'); x=x[:i]+x[i:].replace(x[i:].split('\n')[0],'@@',1)
assert 'struct hkTransform { hkVector4 c[4]; };' in x
D=['hkTransform& operator=(const hkTransform& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; c[3] = o.c[3]; return *this; }',
 'hkTransform& operator=(const hkTransform& o) { hkVector4* d = c; const hkVector4* s = o.c; d[0] = s[0]; d[1] = s[1]; d[2] = s[2]; d[3] = s[3]; return *this; }',
 'hkTransform& operator=(const hkTransform& o) { for (int i = 0; i < 4; i++) c[i] = o.c[i]; return *this; }',
 'struct R { hkVector4 c[3]; }; hkTransform& operator=(const hkTransform& o) { (R&)*this = (const R&)o; c[3] = o.c[3]; return *this; }',
 'const hkVector4& gt() const { return c[3]; } hkVector4& gt() { return c[3]; } hkTransform& operator=(const hkTransform& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; gt() = o.gt(); return *this; }',
 'struct R { hkVector4 a, b, c; }; R& r() { return *(R*)this; } const R& r() const { return *(const R*)this; } hkTransform& operator=(const hkTransform& o) { r().a = o.r().a; r().b = o.r().b; r().c = o.r().c; c[3] = o.c[3]; return *this; }']
for d in D:
 for u in ('t->tr = T0; hkTransform& tr = t->tr;','hkTransform& tr = t->tr; tr = T0;','const hkVector4& po = T0.c[3]; t->tr = T0; hkTransform& tr = t->tr;','t->st(T0); hkTransform& tr = t->tr;'):
  y=x.replace('struct hkTransform { hkVector4 c[4]; };','struct hkTransform { hkVector4 c[4]; hkTransform() {} %s };'%d).replace('@@',u).replace('hkTransform tr; char zz[112]; hkArray<Det> det;','hkTransform tr; char zz[112]; hkArray<Det> det; void st(const hkTransform& o) { tr = o; }')
  if 'po' in u: y=y.replace('input.to, T0.c[3]','input.to, po').replace('input.to, tr3(const_cast<hkTransform&>(T0))','input.to, po')
  J.append((y,(D.index(d),u)))
sy='fn_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:12])
