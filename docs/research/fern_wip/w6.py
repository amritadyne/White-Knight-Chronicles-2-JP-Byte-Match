import w5; from w5 import *
b=dict(F['00b1b0e4'])['1a0']; F.clear()
C0='Vx(float x, float y, float z) { f[0] = x; f[1] = y; f[2] = z; }'; assert C0 in b
V={'0':C0,'1':'Vx(float x, float y, float z) { float* p = (float*)this; p[0] = x; p[1] = y; p[2] = z; }',
'2':'Vx(float x, float y, float z) { float* p = (float*)(u32)this; p[0] = x; p[1] = y; p[2] = z; }',
'3':'float& at(int i) { return ((float*)this)[i]; } Vx(float x, float y, float z) { at(0) = x; at(1) = y; at(2) = z; }',
'4':'Vx(float x, float y, float z) { s3((float*)this, x, y, z); } static void s3(float* p, float x, float y, float z) { p[0] = x; p[1] = y; p[2] = z; }',
'5':'Vx(float x, float y, float z) { sv(x, y, z); } void sv(float x, float y, float z) { f[0] = x; f[1] = y; f[2] = z; }',
'6':'Vx(const float* v) { f[0] = v[0]; f[1] = v[1]; f[2] = v[2]; }','7':'Vx(const float& x, const float& y, const float& z) { f[0] = x; f[1] = y; f[2] = z; }'}
import itertools
for k,v in V.items():
  t=b.replace(C0,v)
  if k=='6': t=t.replace('Vx(v[0], v[1], v[2])','Vx(v)').replace('Vx(v[3], v[4], v[5])','Vx(v + 3)')
  A_('00b1b0e4',k,t)
  if k!='0': 
    A_('00b1b0e4',k+'n',t.replace('union { Qd q; float f[4]; };','Qd q;').replace('f[0]','((float*)this)[0]').replace('f[1]','((float*)this)[1]').replace('f[2]','((float*)this)[2]'))
  A_('00b1b0e4',k+'q',t.replace(TC['a'],'Vx p, q; p.sv(v[0], v[1], v[2]); q.sv(v[3], v[4], v[5]); o->bd.set(p, q);') if k=='5' else t.replace('struct Vx {','struct __attribute__((aligned(16))) Vx {'))
if __name__=='__main__': main()
