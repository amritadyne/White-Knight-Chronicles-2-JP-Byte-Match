from hv1 import *; import gmk
hd=open(S+'/hp/jd3.cpp').read(); i=hd.index('struct hkV {')
t=hd[:i]+'''struct Sh; struct Wb : hkReferencedObject { u32 w[2]; const Sh* m_16; u32 a; void* m_24; u32 b; s8 m_32; u8 z[103]; Wb(const Sh* s, int t) __asm__("._ZN11WO_00e1feacC2EPK27hkReferencedObject_00e1feaci"); virtual ~Wb(); virtual void w0(); };
struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} }; struct Ar2 { u32 d; int n; int c; Ar2() : d(0), n(0), c(0x80000000) {} };
struct Sm { void* d; u16 n; u16 c; Sm() : d(0), n(0), c(0x8000) {} }; struct Sm2 { u32 d; u16 n; u16 c; Sm2() : d(0), n(0), c(0x8000) {} }; struct Sm3 { int d; u16 n; u16 c; Sm3() : d(0), n(0), c(0x8000) {} };
struct Mt { u8 m_0; float m_4, m_8; Mt() : m_4(0.5f), m_8(0.4f) {} };
struct Sp { u32 m_0; u16 m_4; u8 m_6, m_7; Sp() : m_0(0), m_4(0), m_6(3), m_7(1) {} };
struct M0 { u32 zz; M0() {} virtual ~M0(); virtual void m0(); }; struct Mo : M0 { u32 z[12]; void* m_56; Mo() : m_56(0) {} virtual ~Mo() {} virtual void m0(); }; struct Mk : Mo { u32 y[57]; Mk() {} virtual ~Mk(); virtual void m0(); };
struct En : Wb { Mt m_136; void* m_148; float m_152; u32 m_156; void* m_160; u16 m_164; Sm m_168; Ar m_176; Ar2 m_188; void* m_200; u8 m_204; u8 m_205; int m_208; Sp m_212; void* m_220; Mk m_224; Sm2 m_512; Sm3 m_520; void* m_528; En(const Sh* s); virtual ~En(); virtual void w0(); };
En::En(const Sh* s) : Wb(s, 1) { m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0; }
// as ._ZN2EnC1EPK2Sh 00df32f0
'''
if __name__=='__main__': open(S+'/hp/jd6.cpp','w').write(t); go('00df32f0',t,[],m=70)
