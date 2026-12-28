from id3 import *
g='C4 a, b, c; C4& g(int i) { return (&a)[i]; }'
m=[k for k in M3S if g in k][0]
b=rp((M3,m))(b)
Z+=['void z() { q = (V4)vec_splat_s32(0); }','void z() { *(__vector unsigned int*)&q = vec_splat_u32(0); }','void z() { V4 r; r = vec_xor(r, r); q = r; }','void z() { V4 r = (V4){0,0,0,0}; q = r; }','void z() { q = (V4)(0.0f); }','void z() { static const V4 r = {0,0,0,0}; q = r; }','void z() { *this = mz(); } static C4 mz() { C4 r; r.q = (V4){0,0,0,0}; return r; }','void z() { sa(0.0f); } void sa(const float& f) { q = (V4){0,0,0,0}; }','void z() { __vector signed int r = {0,0,0,0}; q = (V4)r; }','void z() { __vector unsigned int r = vec_splat_u32(0); q = (V4)r; }']
C=['struct C4 { %s %s %s };'%('V4 q;',at,z) for z in Z]
s=cds('00e5c8e4',b,[('c4',C4,C),('m3',m,[k for k in M3S if '&a)[i]' in k or 'm[i]' in k]),('t4',T4,T4S)],secs=60,out='hp/id4'); show(s,w=150)
