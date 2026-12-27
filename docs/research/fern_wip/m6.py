from hj import *
from hk1 import HKV,O1
import threading
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
HV='''struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
'''
B22='''struct B22 : hkBaseObject { u16 m_mem, m_ref; B22() { m_ref = 1; } virtual ~B22() {} void* operator new(__SIZE_TYPE__ n) { B22* b = static_cast<B22*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22*>(p)->m_mem, 22); } };
'''
D=[]
def F(a_,sym,body,more=(),**o): D.append((a_,sym,body,list(more),o))

F('00f3f878','._ZN1G1sEv','struct Fl { u8 v; void o(int k) { v |= k; } }; struct G { u32 z[3]; Fl m_12; void s(); };\nvoid G::s() { m_12.o(2); }')
F('00f53560','._ZN2VA1cEf','struct VA : hkReferencedObject { float m_8, m_12, m_16; float c(float v); };\nfloat VA::c(float v) { @{b} }',b=['return -0.5f * m_8 * m_16 * m_12 * __builtin_fabsf(v) * v;','return v * (__builtin_fabsf(v) * (m_12 * (m_16 * (m_8 * -0.5f))));','return -0.5f * m_8 * m_16 * m_12 * v * __builtin_fabsf(v);','float r = m_8 * -0.5f * m_16 * m_12 * __builtin_fabsf(v); return v * r;'])
F('00f575b0','._ZN2TWC1Ev','struct TW : hkReferencedObject { int m_8, m_12; hkArray<void*> m_16; TW(); virtual ~TW(); virtual void t0(); };\nTW::TW() : m_8(0), m_12(0) {}',more=[('._ZN2TWC2Ev','00f578cc')])
F('00f9bbb8','._Z1fPv','struct By { u8 b[4]; };\nvoid f(void* p) { @{b} }',b=['By& x = *(By*)p; u8 a = x.b[0]; x.b[0] = x.b[3]; x.b[3] = a; a = x.b[1]; x.b[1] = x.b[2]; x.b[2] = a;','u8* x = (u8*)p; u8 a = x[0]; x[0] = x[3]; x[3] = a; u8 c = x[1]; x[1] = x[2]; x[2] = c;'])
F('00f9d91c','._Z1ffPvRK2Q4','struct Q4 { float x, y, z, w; };\nQ4 f(float s, void*, const Q4& q) { @{b} }',b=['Q4 r; r.x = q.x * s; r.y = q.y * s; r.z = q.z * s; r.w = q.w * s; return r;','Q4 r; r.x = s * q.x; r.y = q.y * s; r.z = s * q.z; r.w = s * q.w; return r;','Q4 r = { q.x * s, q.y * s, q.z * s, q.w * s }; return r;'])
F('00f9dde8','._Z1fRK2Q4','struct Q4 { float x, y, z, w; @{c} };\nQ4 f(const Q4& q) { @{b} }',c=['Q4(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } Q4() {}','Q4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} Q4() {}'],b=['return Q4(__builtin_fabsf(q.x), __builtin_fabsf(q.y), __builtin_fabsf(q.z), __builtin_fabsf(q.w));','Q4 r; r.x = __builtin_fabsf(q.x); r.y = __builtin_fabsf(q.y); r.z = __builtin_fabsf(q.z); r.w = __builtin_fabsf(q.w); return r;'])
F('00f9d91c','._ZNK2Q4mlEf','struct Q4 { float x, y, z, w; @{c} Q4 operator*(float s) const; };\nQ4 Q4::operator*(float s) const { return Q4(@{a}x@{b}, y * s, @{a}z@{b}, @{a}w@{b}); }',c=['Q4(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } Q4() {}','Q4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} Q4() {}'],a=['s * ',''],b=['',' * s'])
D.pop()
F('00fd9ca8','._Z1fP2Npi','struct Np { int a, b; }; @{h}\nvoid f(Np* p, int i) { @{b} }',h=['','struct Nq { int a, b; Nq() { b = 0; a = 0x7fffffff; } };','struct Nq { int a, b; Nq() : a(0x7fffffff), b(0) {} };'],b=['Np t = { 0x7fffffff, 0 }; p[i] = t;','Np t; t.a = 0x7fffffff; t.b = 0; p[i] = t;','Np t; t.b = 0; t.a = 0x7fffffff; p[i] = t;'])
F('00fe58fc','._ZN1B1aERP2Cmih','struct Cm { u8 a, b, c, d; u16 m_4, m_6; int m_8, m_12; u32 z[8]; }; struct Cx { u32 w[4]; }; struct B { u32 z[64]; int m_256; u32 y[7]; int m_288; u32 x[3]; int m_304; void a(Cm*& c, int k, u8 t); };\nvoid B::a(Cm*& p, int k, u8 t) { @{b} }',b=['Cm* c = p; c->d = 1; c->b = t; c->m_4 = m_288; c->m_6 = m_304; c->m_8 = k; c->m_12 = m_256; p = (Cm*)((char*)c + 16);','Cm* c = p; c->b = t; c->d = 1; c->m_4 = m_288; c->m_6 = m_304; c->m_8 = k; c->m_12 = m_256; p = (Cm*)((char*)c + 16);','Cm* c = p; p = (Cm*)((char*)c + 16); c->d = 1; c->b = t; c->m_4 = m_288; c->m_6 = m_304; c->m_8 = k; c->m_12 = m_256;'])
F('00fe9538','._Z1fRK3hkViRP2C2',HV+'struct C2 { union { V4 q; u8 b[16]; } u; int m_16; u32 z[3]; };\nvoid f(const hkV& v, int k, C2*& p) { @{b} }',b=['C2* c = p; c->u.q = v.q; c->u.b[3] = 26; c->m_16 = k; p = c + 1;','C2* c = p; c->u.q = v.q; c->m_16 = k; c->u.b[3] = 26; p = c + 1;','C2& c = *p; p++; c.u.q = v.q; c.u.b[3] = 26; c.m_16 = k;','C2& c = *p; p++; c.u.q = v.q; c.m_16 = k; c.u.b[3] = 26;'])
F('00fe9560','._Z1fRK3hkVS1_RP2C2',HV+'struct C2 { union { V4 q; u8 b[16]; } u; hkV m_16; };\nvoid f(const hkV& v, const hkV& w, C2*& p) { @{b} }',b=['C2* c = p; c->u.q = v.q; c->u.b[3] = 25; c->m_16 = w; p = c + 1;','C2* c = p; c->u.q = v.q; c->m_16 = w; c->u.b[3] = 25; p = c + 1;','C2& c = *p; p++; c.u.q = v.q; c.u.b[3] = 25; c.m_16 = w;','C2& c = *p; p++; c.u.q = v.q; c.m_16 = w; c.u.b[3] = 25;'])
F('00e0bc4c','._ZN2NFD2Ev','struct CF : hkReferencedObject { virtual ~CF() {} virtual void c0(); }; struct CM : hkReferencedObject { virtual ~CM() {} virtual void m0(); }; struct NM : CM { @{n} }; struct NF : CF { NM m_8; virtual ~NF(); virtual void n0(); };\nNF::~NF() {}',n=['','virtual void n1();'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
