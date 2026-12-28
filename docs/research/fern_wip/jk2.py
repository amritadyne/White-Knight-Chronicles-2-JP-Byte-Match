from hv1 import *; from cds import *; import gmk
s=open(S+'/best/00c8a40c.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00c8a40c',s)
i=s.index('struct M3 { hkV c[3];'); e=s.index('// as',i)
T='''struct M3 { hkV a, b, c; M3() {} hkV& col(int i) { return (&a)[i]; } const hkV& col(int i) const { return (&a)[i]; } float& operator()(int r, int k) { return col(k)(r); } void zr() { ZR } void sd(float x, float y, float z) { SD } void mu(const M3& a, const M3& b) __asm__("fn_00cc0ab4"); }; struct Ro : M3 { void s(const hkV& q) __asm__("fn_00c8945c"); };
struct T4 { Ro r; hkV t; T4() {} void st(const M3& a, const hkV& b) { STB } void g(float* o) const __asm__("._ZNK11Tr_00c89a203getEPf"); };
struct QT { hkV m_0, m_16, m_32; void g(float* o) const; };
void QT::g(float* o) const { BODY t.g(o); }
'''
zr='col(0).zero(); col(1).zero(); col(2).zero();'
sd='zr(); (*this)(0, 0) = x; (*this)(1, 1) = y; (*this)(2, 2) = z;'
bd='Ro r; r.s(m_16); M3 s; s.zr(); s.sd(m_32(0), m_32(1), m_32(2)); M3 p; p.mu(r, s); T4 t; t.st(p, m_0);'
stb='(M3&)r = a; t = b;'
t=s[:i]+T.replace('SD',sd).replace('BODY',bd).replace('STB',stb).replace('ZR',zr)+s[e:]
if __name__=='__main__':
  r=cds('00c8a40c',t,[('zr',zr,['(&a)[0].zero(); (&a)[1].zero(); (&a)[2].zero();','a.zero(); b.zero(); c.zero();','for (int i = 0; i < 3; i++) col(i).zero();','a.zero(); col(1).zero(); col(2).zero();']),('stb',stb,['r.a = a.a; r.b = a.b; r.c = a.c; t = b;','t = b; r.a = a.a; r.b = a.b; r.c = a.c;','const hkV q = b; (M3&)r = a; t = q;','t = b; (M3&)r = a;','r = (const Ro&)a; t = b;']),
   ('sd',sd,['zr(); a(0) = x; b(1) = y; c(2) = z;','zr(); hkV* const p = &a; p[0](0) = x; p[1](1) = y; p[2](2) = z;','col(0).zero(); a(0) = x; col(1).zero(); b(1) = y; col(2).zero(); c(2) = z;']),
   ('bd','M3 s; s.zr(); s.sd(m_32(0), m_32(1), m_32(2)); M3 p; p.mu(r, s); T4 t; t.st(p, m_0);',['M3 s; s.sd(m_32(0), m_32(1), m_32(2)); M3 p; p.mu(r, s); T4 t; t.st(p, m_0);','M3 s; s.zr(); const hkV& q = m_32; s.sd(q(0), q(1), q(2)); M3 p; p.mu(r, s); T4 t; t.st(p, m_0);','M3 s; s.zr(); s.sd(m_32(0), m_32(1), m_32(2)); Ro p; p.mu(r, s); T4 t; t.t = m_0; t.r = p;','M3 s; s.zr(); s.sd(m_32(0), m_32(1), m_32(2)); Ro p; p.mu(r, s); T4 t; t.r = p; t.t = m_0;']),
   ('z','void zero() { V4 z = {0,0,0,0}; q = z; }',['void zero() { q = (V4)vec_splat_u32(0); }','void zero() { const V4 z = {0,0,0,0}; q = z; }'])],secs=80,out='hp/jk2'); raw(r,n=0,m=70)
