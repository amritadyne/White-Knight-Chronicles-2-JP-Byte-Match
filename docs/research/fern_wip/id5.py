from id3 import *
g='C4 a, b, c; C4& g(int i) { return (&a)[i]; }'; m=[k for k in M3S if g in k][0]
b=rp((M3,m))(b); init('00e5c8e4',b)
Z=['void z() { q = (V4){0.0f,0.0f,0.0f,0.0f}; }','void z() { const V4 r = {0.0f,0.0f,0.0f,0.0f}; q = r; }','void z() { V4 r; r = vec_xor(r, r); q = r; }','void z() { q = (V4)(vector unsigned int){0,0,0,0}; }','void z() { ((float*)&q)[0] = 0; q = (V4){0,0,0,0}; }','C4& z() { q = (V4){0.0f,0.0f,0.0f,0.0f}; return *this; }','void z() { V4* p = &q; *p = (V4){0.0f,0.0f,0.0f,0.0f}; }','void z() { vec_st((V4){0.0f,0.0f,0.0f,0.0f}, 0, (float*)&q); }','void z() { vec_st((V4){0.0f,0.0f,0.0f,0.0f}, 0, &q); }','void z() { union { V4 v; float f[4]; } u; u.v = (V4){0,0,0,0}; q = u.v; }']
fl=['float& operator()(int i) { return ((float*)&q)[i]; }','float& operator()(int i) { return ((float*)this)[i]; }','float& operator()(int i) { float* p = (float*)&q; return p[i]; }']
J=[]
for z in Z:
  for f in fl:
    for k in M3S: 
      if '&a)' in k or 'g(int' in k: J.append((rp((C4,'struct C4 { V4 q; %s %s };'%(f,z)),(m,k))(b),(Z.index(z),fl.index(f),M3S.index(k))))
ev(J,out='hp/id5',top=8); s=open(S+'/hp/id5.cpp').read(); print([l[:300] for l in s.split('\n') if 'struct C4' in l or 'struct M3' in l]); show(s,w=150)
