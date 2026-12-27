from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
VEC='''struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } void setAll(float f) { @{sa} } };
'''
SA=['union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_splat(t.q, 0);','V4 t; *(float*)&t = f; q = vec_splat(t, 0);']
if '1' in W: # extended mesh
    go('00d82474','._ZN2EMC1Efi',VEC+'''struct Sh : hkReferencedObject { u32 m_8; int m_12; virtual void s0(); }; struct Ct { virtual void c0(); }; struct SC : Sh, Ct { @{pd} SC(int t, int c) __asm__("._ZN18hkpShapeCollectionC2Eii"); '''+VF('s',15).replace('virtual void s0();','')+''' };
struct Sb { u8 m_t, m_st; u16 m_2; const void* m_4; u16 m_8, m_10; const void* m_12; u32 m_16; Sb(int t)@{cj} { @{cb} } };
struct TS : Sb { u32 z[7]; hkV m_48; u32 y[2]; u8 m_72, m_73; u32 m_76; int m_80; TS() : Sb(0)@{ti} { @{t} } };
struct EM : SC { TS m_32; hkV m_128, m_144, m_160; int m_176; @{tz} m_180; int m_184, m_188; @{tz} m_192, m_196; hkArray<int> m_200; u8 m_212; int m_216; float m_220; EM(float r, int n); virtual void e0(); };
EM::EM(float r, int n) : SC(14, 1) { @{B} }''',dict(O1,sa=SA,pd=['u8 m_20, m_21;','u32 m_20;'],ci=[': m_t(t), m_st(1), m_2(0), m_4(0), m_8(0), m_10(1), m_12(0), m_16(0) {}','{ m_t = t; m_st = 1; m_2 = 0; m_4 = 0; m_8 = 0; m_10 = 1; m_12 = 0; m_16 = 0; }','{ m_t = t; m_10 = 1; m_4 = 0; m_2 = 0; m_st = 1; m_8 = 0; m_12 = 0; m_16 = 0; }'],ti=[''],cj=['',': m_t(t)',': m_t(t), m_st(1)',': m_t(t), m_st(1), m_2(0), m_4(0), m_8(0)'],cb=Perm(['m_t = t;','m_10 = 1;','m_st = 1;','m_8 = 0;','m_2 = 0;','m_12 = 0;','m_4 = 0;','m_16 = 0;']),t=Perm(['m_48.zero();','m_73 = 0;','m_80 = 0;']),
      tz=['int','void*'],B=Perm(['m_180 = 0;','m_184 = 0;','m_192 = 0;','m_196 = 0;','m_176 = n;','m_128.setAll(1.0f);','m_144.setAll(-3.40282e+38f);','m_160.zero();','m_220 = r;','m_212 = 6;','m_216 = 0;'])),T,both('._ZN2EMC1Efi','00d827d8'),hk=HKV)
if '2' in W: # entity finish ctor
    M='''struct Mo : hkReferencedObject { u8 m_t; u8 z[277]; s16 m_g; @{mc} virtual void m0(); }; '''
    N=['SP','BX','KF','FX','CH']
    M+=' '.join('struct %s : Mo { %s(FF f) : Mo(f) { } virtual void m1(); };'%(n,n) for n in N)+' @{tb} @{lv} @{lk} struct MX : @{mb} { MX(FF f) : @{mb}(f) { } virtual void m2(); };'
    go('00df3498','._ZN2ENC1E24hkFinishLoadedObjectFlag','''typedef hkFinishLoadedObjectFlag FF;
struct WO : hkReferencedObject { u32 z[38]; WO(FF f) __asm__("fn_00e1fdfc"); virtual void w0(); };
template <class X> struct SA { X* d; u16 n, c; @{sc} }; '''+M+'''
struct EN : WO { u32 z0[2]; SA<int> m_168; hkArray<int> m_176, m_188; u32 z1[6]; MX m_224; @{ar} EN(FF f); virtual void e0(); };
EN::EN(FF f) : WO(f), m_224(f)@{si} { if (f.m_finishing) { @{sw} { case 2: new (m) SP(f); break; case 3: new (m) BX(f); break; case 4: new (m) KF(f); break; case 5: new (m) FX(f); break; case 6: @{t6} break; case 7: new (m) CH(f); break; } } }''',dict(O1,t6=['new (m) TB(f);','{ TB* t = new (m) TB(f); }','new (&m_224) TB(f);'],tb=['struct TB : BX { TB(FF f) : BX(f) {} virtual void m1(); };','struct TB : Mo { TB(FF f); virtual void m1(); }; inline TB::TB(FF f) : Mo(f) {}','struct TB : Mo { TB(FF f) : Mo(f) { if (f.m_finishing) {} } virtual void m1(); };','struct TB : KF { TB(FF f) : KF(f) {} virtual void m1(); };'],ar=['SA<int> m_512, m_520;','SA<int> m_512; SA<void*> m_520;','struct Ex { SA<int> a, b; } m_512;','struct Ex { SA<int> a, b; Ex() {} } m_512;'],si=[''],mb=['KF','RM','KG'],lv=['struct RM : KF { RM(FF f) : KF(f) {} };','struct RM : KF { RM(FF f) : KF(f) {} virtual void r0(); };'],lk=['struct KG : Mo { KG(FF f) : Mo(f) { if (f.m_finishing) { } } virtual void m1(); };'],sw=['Mo* m = &m_224; switch (m->m_t)','void* m = &m_224; switch (m_224.m_t)'],mc=['Mo(FF f) : hkReferencedObject(f) { if (f.m_finishing) { @{g} } }'],g=['union { float f; s16 h[2]; } u; u.f = 1.0f; m_g = u.h[0];','m_g = 16256;'],sc=['SA() { @{s3} }','SA() : d(0), n(0), c(0x8000) {}','SA() : d(0) { @{s2} }'],s3=Perm(['d = 0;','n = 0;','c = 0x8000;']),s2=Perm(['n = 0;','c = 0x8000;'])),T,both('._ZN2ENC1E24hkFinishLoadedObjectFlag','00df3670'),hk=HKV)
