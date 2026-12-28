from hv1 import *
s=open(S+'/hp/exc_bfa4_1.cpp').read(); init('00c8bfa4',s); J=[(s,'0')]
def r(*ps):
  t=s
  for a,b in ps:
    assert a in t,a; t=t.replace(a,b)
  return t
I='const int i = bi(f);'
V={}
E='((u32)i >> 23) & 255'
for n,x in enumerate(['(i & 0x7f800000) >> 23','(int)((u32)(i & 0x7f800000) >> 23)','(u8)(i >> 23)','(i & 0x7fffffff) >> 23','((u32)(i << 1)) >> 24','(int)(((u64)(u32)i << 33) >> 56)','(i >> 23) & 0xff']): V['e%d'%n]=[(E,x)]
for n,x in enumerate(['(u32)(i << 1) >> 1','i & ~0x80000000','i & 0x7fffffff']): V['z%d'%n]=[('i & 0x7fffffff',x)]
for n,x in enumerate(['i & (-(int)(z == 0))','i - (i & z)','z ? 0 : i','i ^ (i & z)']): V['x%d'%n]=[('(i & ~z)',x)]
for n,x in enumerate(['const int s = (sm & 23) + (-k & sm); const int s0 = 0;','const int s0 = 23 & sm; const int s = s0 - rs;','const int s0 = 23 * (sm & 1); const int s = s0 - rs;','const int s0 = (sm & 23) | (ns_ & 0); const int s = s0 - rs;']): V['s%d'%n]=[('const int s0 = (sm & 23); const int s = s0 - rs;',x.replace('ns_','~sm'))]
V['k1']=[('const int k = 23 - e;','const int mb = 23; const int k = mb - e;'),('(sm & 23)','(sm & mb)')]
V['k2']=[('const int k = 23 - e;','const int k = -(e - 23);')]
V['inl']=[('int f_(float f) {','static inline int se(int m, int a, int b) { return (a & m) | (b & ~m); } int f_(float f) {'),('const int s0 = (sm & 23); const int s = s0 - rs;','const int s = se(sm, 23, 0) - rs;')]
V['inl2']=[('int f_(float f) {','static inline int se(int m, int a, int b) { return (a & m) | (b & ~m); } int f_(float f) {'),('const int s0 = (sm & 23); const int s = s0 - rs;','const int s = 23 - se(sm, k, 23);')]
V['inl3']=[('int f_(float f) {','static inline int an(int a, int b) { return a & b; } int f_(float f) {'),('(sm & 23)','an(23, sm)'),('(k & sm)','an(k, sm)')]
for k,v in V.items(): J.append((r(*v),k))
ev(J,out='hp/js3')
