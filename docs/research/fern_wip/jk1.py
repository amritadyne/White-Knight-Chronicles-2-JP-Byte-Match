from hv1 import *; from cds import *; import gmk
s=open(S+'/best/00c8a40c.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00c8a40c',s); print(gmk.Y)
i=s.index('struct M3 { hkV c[3];'); e=s.index('// as',i)
T='''struct M3 { hkV c[3]; M3() {} float& operator()(int r, int k) { return c[k](r); } void zr() { c[0].zero(); c[1].zero(); c[2].zero(); } void sd(float x, float y, float z) { SD } void mu(const M3& a, const M3& b) __asm__("fn_00cc0ab4"); }; struct Ro : M3 { void s(const hkV& q) __asm__("fn_00c8945c"); };
struct T4 { Ro r; hkV t; T4() {} T4(const Ro& a, const hkV& b) : r(a), t(b) {} void st(const M3& a, const hkV& b) { STB } void g(float* o) const __asm__("._ZNK11Tr_00c89a203getEPf"); };
struct QT { hkV m_0, m_16, m_32; void g(float* o) const; };
void QT::g(float* o) const { BODY t.g(o); }
'''
sd='zr(); c[0](0) = x; c[1](1) = y; c[2](2) = z;'
bd='Ro r; r.s(m_16); M3 s; s.zr(); s.sd(m_32(0), m_32(1), m_32(2)); M3 p; p.mu(r, s); T4 t; t.st(p, m_0);'
stb='t = b; r.c[0] = a.c[0]; r.c[1] = a.c[1]; r.c[2] = a.c[2];'
t=s[:i]+T.replace('SD',sd).replace('BODY',bd).replace('STB',stb)+s[e:]
if __name__=='__main__':
  r=cds('00c8a40c',t,[('stb',stb,['r.c[0] = a.c[0]; r.c[1] = a.c[1]; r.c[2] = a.c[2]; t = b;','const hkV q = b; r.c[0] = a.c[0]; r.c[1] = a.c[1]; r.c[2] = a.c[2]; t = q;','(M3&)r = a; t = b;','t = b; (M3&)r = a;']),
   ('sd',sd,['zr(); (*this)(0, 0) = x; (*this)(1, 1) = y; (*this)(2, 2) = z;','hkV* const p = c; p[0].zero(); p[0](0) = x; p[1].zero(); p[1](1) = y; p[2].zero(); p[2](2) = z;','c[0].zero(); c[1].zero(); c[2].zero(); c[0](0) = x; c[1](1) = y; c[2](2) = z;','c[0](0) = x; c[1](1) = y; c[2](2) = z;']),
   ('bd','Ro r; r.s(m_16); M3 s; s.zr(); s.sd(m_32(0), m_32(1), m_32(2));',['Ro r; r.s(m_16); M3 s; s.sd(m_32(0), m_32(1), m_32(2));','Ro r; r.s(m_16); M3 s; s.zr(); const hkV& q = m_32; s.sd(q(0), q(1), q(2));','Ro r; r.s(m_16); M3 s; s.zr(); s.zr(); const float* const q = (const float*)&m_32; s.c[0](0) = q[0]; s.c[1](1) = q[1]; s.c[2](2) = q[2];','M3 s; Ro r; r.s(m_16); s.zr(); s.sd(m_32(0), m_32(1), m_32(2));','Ro r; M3 s; r.s(m_16); s.zr(); s.sd(m_32(0), m_32(1), m_32(2));']),
   ('z','void zero() { V4 z = {0,0,0,0}; q = z; }',['void zero() { q = (V4)vec_splat_u32(0); }','void zero() { const V4 z = {0,0,0,0}; q = z; }','void zero() { q = vec_xor(q, q); }']),
   ('op','float& operator()(int i) { return ((float*)&q)[i]; } const',['float& operator()(int i) { return ((union { V4 v; float r[4]; }*)&q)->r[i]; } const'])],secs=60,out='hp/jk1'); raw(r,n=0,m=70)
