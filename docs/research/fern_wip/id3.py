from id2 import *; from cds import *
b=build(I)
C4=b[b.index('struct C4 {'):b.index('struct M3 {')].rstrip('\n'); M3=b[b.index('struct M3 {'):b.index('struct T4 {')].rstrip('\n'); T4=b[b.index('struct T4 {'):b.index('struct Cd :')].rstrip('\n')
at='float& operator()(int i) { return ((float*)&q)[i]; }'
AT=[at,'float& operator()(int i) { return ((float*)this)[i]; }','float& operator()(int i) { return f[i]; }','__attribute__((always_inline)) float& operator()(int i) { return *((float*)&q + i); }']
Z=['void z() { const V4 z = {0,0,0,0}; q = z; }','void z() { q = vec_xor(q, q); }','void z() { q = (V4){0,0,0,0}; }','void z() { V4 z; z = vec_splat_u32(0); q = z; }','void z() { V4 t = q; q = vec_xor(t, t); }']
C4S=['struct C4 { %s %s %s };'%('union { V4 q; float f[4]; };' if 'f[i]' in k else 'V4 q;',k,z) for k in AT for z in Z]
fl='a(0) = 1.0f; b(1) = 1.0f; c(2) = 1.0f;'
M3S=[]
for d,g in (('C4 a, b, c;',('a','b','c')),('C4 m[3];',('m[0]','m[1]','m[2]')),('C4 a, b, c; C4& g(int i) { return (&a)[i]; }',('g(0)','g(1)','g(2)')),('C4 m[3]; C4& g(int i) { return m[i]; }',('g(0)','g(1)','g(2)')),('C4 a, b, c; float& e(int r, int k) { return ((float*)(&a + k))[r]; }','e'),('C4 a, b, c; float& e(int r, int k) { return (&a)[k](r); }','e')):
  if g=='e': gz=('a','b','c'); F='e(0, 0) = 1.0f; e(1, 1) = 1.0f; e(2, 2) = 1.0f;'
  else: gz=g; F=' '.join('%s(%d) = 1.0f;'%(g[k],k) for k in range(3))
  z=' '.join('%s.z();'%q for q in gz)
  M3S.append('struct M3 { %s void idn() { %s %s } };'%(d,z,F))
  M3S.append('struct M3 { %s void zr() { %s } void idn() { zr(); %s } };'%(d,z,F))
  M3S.append('struct M3 { %s void sd(float f) { %s %s } void idn() { sd(1.0f); } };'%(d,z,F.replace('1.0f','f')))
  M3S.append('struct M3 { %s void idn() { C4& x = %s; C4& y = %s; C4& w = %s; x.z(); y.z(); w.z(); x(0) = 1.0f; y(1) = 1.0f; w(2) = 1.0f; } };'%((d,)+tuple(gz)))
  M3S.append('struct M3 { %s void idn() { %s } };'%(d,' '.join('%s.z(); %s'%(gz[k],F.split(';')[k]+';') for k in range(3))))
T4S=[T4,'struct T4 { M3 r; C4 t; void idn() { t.z(); r.idn(); } };','struct T4 : M3 { C4 t; void idn() { M3::idn(); t.z(); } };','struct T4 { M3 r; C4 t; C4& tr() { return t; } M3& ro() { return r; } void idn() { ro().idn(); tr().z(); } };']
if __name__=='__main__':
  s=cds('00e5c8e4',b,[('c4',C4,C4S),('m3',M3,M3S),('t4',T4,T4S)],secs=60,out='hp/id3'); show(s,w=150)
