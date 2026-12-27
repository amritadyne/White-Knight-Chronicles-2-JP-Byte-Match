from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W:
    go('00f763dc','._ZN2DCC1EPv6hkBoolS_','''struct hkV { V4 q; void set(float a, float b, float c, float d) { @{se} } };
struct AC : hkReferencedObject { u32 m_8; float m_12; u32 z[6]; void* m_40; u32 m_44[3]; float m_56; AC(void* b) __asm__("fn_00f9a088"); virtual void a0(); };
struct DC : AC { float m_60, m_64; int m_68, m_72; void* m_76; hkV m_80, m_96; float m_112, m_116; int m_120; @{t1} m_124; @{t2} m_128; hkArray<int> m_132; void s1() { @{D} } void st(int k) { m_120 = k; @{D} } void in(int) { @{E1} @{D} } void out(int) { @{E2} @{D} } DC(void* b, hkBool f, void* p); virtual void d0(); };
DC::DC(void* b, hkBool f, void* p) : AC(b)@{I} { @{B} @{C} }''',dict(O1,se=['V4 v = {a, b, c, d}; q = v;','union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q;'],I=[''],
      B=Perm(['m_60 = 1.0f;','m_64 = 1.0f;','m_68 = 0;','m_72 = 0;','m_76 = p;','m_80.set(0, 0, 1.0f, 1.0f);','m_96.set(1.0f, 1.0f, 0, 0);','m_40 = b;']),
      C=['if (f) { m_12 = 1.0f; m_120 = 1; @{D} return; } m_12 = 0; m_120 = 3; @{D}','if (f) { @{E1} } else { @{E2} } @{D}','if (!f) { @{E2} } else { @{E1} } @{D}','if (f) { @{E1} s1(); } else { @{E2} s1(); }','if (f) { m_12 = 1.0f; st(1); } else { m_12 = 0; st(3); }','if (!f) { m_12 = 0; st(3); } else { m_12 = 1.0f; st(1); }','m_12 = f ? 1.0f : 0; m_120 = f ? 1 : 3; @{D}','if (f) { in(0); } else { out(0); }','if (f) { m_12 = 1.0f; m_120 = 1; @{D} } else { m_12 = 0; m_120 = 3; @{D} }','if (f) { m_12 = 1.0f; m_120 = 1; } else { m_12 = 0; m_120 = 3; } @{D}','if (f) { m_120 = 1; m_12 = 1.0f; } else { m_120 = 3; m_12 = 0; } @{D}'],D=Perm(['m_116 = 1.0f;','m_112 = 10.0f;','m_128 = 0;','m_124 = @{fz};']),t1=['int','float'],t2=['int','float'],fz=['0','0.0f'],E1=['m_12 = 1.0f; m_120 = 1;','m_120 = 1; m_12 = 1.0f;'],E2=['m_12 = 0; m_120 = 3;','m_120 = 3; m_12 = 0;']),T,both('._ZN2DCC1EPv6hkBoolS_','00f76ae0'),hk=HKV)
if '2' in W:
    go('00cf40f0','._ZN2VRC1EPK2NR','''struct SM { int m[3]; SM() __asm__("fn_01056a94"); };
struct Cs { const void* p; };
struct NR : hkReferencedObject { virtual const void* n1(const char*); virtual const void* n2(const char*); virtual void getClasses(hkArray<const void*>& a) const; };
struct DR : NR { const char* m_8; SM m_12; DR() : m_8(0) {} virtual void d0(); virtual void reg(const void* c, const char* n); void merge(const NR& r) { @{X} } };
struct VR : DR { VR(const NR* r); virtual void v0(); };
VR::VR(const NR* r) { if (r) @{Y} }''',dict(O1,X=['hkArray<const void*> cs; r.getClasses(cs); for (int i = 0; i < cs.getSize(); ++i) reg(cs[i], 0);','hkArray<const void*> cs; r.getClasses(cs); for (int i = 0; i < cs.m_size; i++) { const void* c = cs[i]; reg(c, 0); }'],Y=['merge(*r);','{ hkArray<const void*> cs; r->getClasses(cs); for (int i = 0; i < cs.getSize(); ++i) reg(cs[i], 0); }']),T,both('._ZN2VRC1EPK2NR','00cf4258'),hk=HKV)
if '3' in W: # binary packfile reader dtor
    go('00cdbcc8','._ZN2BPD1Ev','''struct TM3 { u32 z[9]; int m_max; struct FL { void* head; int cnt; void put(void* p) { void** q = (void**)p; cnt++; *q = head; head = q; } } m_free[40]; void full(int row, void* p, int c) __asm__("fn_00c8e590");
  void fr(int row, void* p, int c) { @{fr} } };
struct PR : hkReferencedObject { u32 z8[4]; void* m_24; u32 z9[2]; virtual ~PR() __asm__("fn_00cda800"); virtual void p0(); }; template <class X> struct RP { X* m_p; @{rp} };
template <class X> struct HA : hkArray<X> { void operator delete(void* p) { ((TM3*)TM)->fr(1, p, 24); } };
struct X8 { int a, b; };
struct BP : PR { hkArray<int> m_36; u32 z[17]; HA<X8>* m_116; hkReferencedObject* m_120; RP<hkReferencedObject> m_124; virtual ~BP(); virtual void b0(); };
BP::~BP() { @{B} }''',dict(O1,fr=['if (m_free[row].cnt < m_max) m_free[row].put(p); else full(row, p, c);','if (m_free[row].cnt >= m_max) full(row, p, c); else m_free[row].put(p);'],rp=['~RP() { if (m_p) m_p->removeReference(); m_p = 0; }'],B=['delete m_120; delete m_116; ((hkReferencedObject*)m_24)->removeReference();']),T,both('._ZN2BPD1Ev','00cdbe58'),hk=HKV)
