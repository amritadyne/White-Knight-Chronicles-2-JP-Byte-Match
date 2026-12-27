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



SPL='static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }\n'
IQ='static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); }'
def O_(n): return VF('o',n)
TF='struct Tf { hkV c[4]; };'
IXS=['for (int i = 0; i < a.getSize(); i++) { if ((@{ct})a[i] == e) return i; } return -1;','const int n = a.getSize(); for (int i = 0; i < n; i++) { if ((@{ct})a[i] == e) return i; } return -1;','const int n = a.getSize(); for (int i = 0; i < n; i++) { if (e == (@{ct})a[i]) return i; } return -1;']
RMS=['a.m_size--; a.m_data[i] = a.m_data[a.m_size];','const int n = --a.m_size; void** d = a.m_data; d[i] = d[n];','a.m_size--; void** d = a.m_data; d[i] = d[a.m_size];','const int n = --a.m_size; u32 d = (u32)a.m_data; *(void**)(d + i * 4) = a.m_data[n];','a.m_size--; *(void**)((char*)a.m_data + i * 4) = a.m_data[a.m_size];']
for a,fn,o in (('00dd3808','fn_00c922e8',12),('00f54ba4','fn_01057224',2)):
    F(a,'._ZN2CL1rE'+'Pv','extern "C" void '+fn+'(void* p); struct CL { u32 z[%d]; hkArray<@{et}> m_a; void r(void* p); }; static inline int ix(const hkArray<@{et}>& a, @{ct} e) { @{x} } static inline void rm(hkArray<@{et}>& a, int i) { @{m} }\nvoid CL::r(void* p) { rm(m_a, ix(m_a, (@{ct})p)); '%o+fn+'(p); }',ct=['int','u32'],et=['void*'],x=IXS,m=RMS)
F('00e70550','._ZN2SI1rEP2Ac','struct Ac { u32 z[3]; void* m_12; }; struct SI { u32 z[9]; u32 a : 8; u32 b : 2; u32 b2 : 2; u32 c : 2; u32 d : 18; u32 y[4]; hkArray<void*> m_56; void r(Ac* e); }; static inline int ix(const hkArray<void*>& a, @{ct} e) { @{x} }\nvoid SI::r(Ac* e) { m_56[ix(m_56, (@{ct})e)] = 0; e->m_12 = 0; b = 1; c = 1; }',x=IXS,ct=['int','u32'])
F('00f2af20','._ZN2PM1rEPv','struct PM { u32 z[13]; hkArray<void*> m_52; hkBool r(void* p); }; static inline int ix(const hkArray<void*>& a, @{ct} e) { @{x} } static inline void rm(hkArray<void*>& a, int i) { @{m} }\nhkBool PM::r(void* p) { @{b} }',x=IXS,ct=['int'],m=RMS,b=['if (!p) return false; int i = ix(m_52, (int)p); if (i < 0) return false; rm(m_52, i); return true;','if (!p) return false; hkArray<void*>& a = m_52; for (int i = 0; i < a.m_size; i++) { if ((int)a[i] == (int)p) { rm(a, i); return true; } } return false;'])
AGH='struct Mg; struct C0 : hkReferencedObject { Mg* m_8; C0(Mg* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1 : C0 { C1(Mg* m) : C0(m) {} virtual void a1(); }; struct C2 : C1 { C2(Mg* m) : C1(m) {} virtual void a2(); }; struct C3 : C2 { C3(Mg* m) : C2(m) {} virtual void a3(); }; struct Cd { const char* m_0; };'
ID=['struct Id { u16 v; Id() : v(0xffff) {} };']
for a,fl in (('00dba35c',0),('00db9f2c',1)):
    F(a,'._Z1fRK2CdS1_PKvP2Mg',AGH+'@{id} extern "C" void fn_00ede078(const void* v, void* o); struct ST : @{ba} { @{it} m_12; u32 m_16[4]; ST(const Cd& a, const Cd& b, Mg* m) : @{ba}(m) { @{ii} fn_00ede078(@{p}.m_0 + 32, m_16); } virtual void s0(); }; struct SU : ST { SU(const Cd& a, const Cd& b, Mg* m) : ST(a, b, m) {} virtual void s0(); };\nvoid* f(const Cd& a, const Cd& b, const void*, Mg* m) { return new @{n}(a, b, m); }',ba=['C0','C1','C2','C3'],id=ID,it=['u16','Id'],ii=['m_12 = 0xffff;',''],p=['ab'[1-fl]],n=[('ST','SU')[fl]])
for a,fl in (('00db6168',0),('00db5dcc',1)):
    F(a,'._Z1fRK2CdS1_PKvP2Mg',AGH+'extern "C" void fn_00eddd60(const void* v, void* o); struct ST : @{ba} { u16 m_12, m_14, m_16; u32 m_20[5]; ST(const Cd& a, const Cd& b, Mg* m) : @{ba}(m) { @{ii} fn_00eddd60(@{p}.m_0 + 32, m_20); } virtual void s0(); }; struct SU : ST { SU(const Cd& a, const Cd& b, Mg* m) : ST(a, b, m) {} virtual void s0(); };\nvoid* f(const Cd& a, const Cd& b, const void*, Mg* m) { return new @{n}(a, b, m); }',ba=['C0','C1','C2'],ii=['m_16 = 0xffff; m_12 = 0xffff; m_14 = 0xffff;','m_12 = m_14 = m_16 = 0xffff;','m_16 = 0xffff; m_14 = 0xffff; m_12 = 0xffff;','m_12 = 0xffff; m_14 = 0xffff; m_16 = 0xffff;'],p=['ab'[1-fl]],n=[('ST','SU')[fl]])
F('00db2458','._Z1fPvPKvRK2CdP2Mg',AGH+'struct A3 { void* d; int n; int c; A3() : d(0), n(0), c(0x80000000) {} }; extern "C" void fn_00e7c0b8(A3& a); struct LA : @{ba} { const void* m_12; A3 m_16; LA(const Cd& b, Mg* m) : @{ba}(m) { m_12 = b.m_0; fn_00e7c0b8(m_16); } virtual void s0(); }; struct LB : LA { LB(const Cd& b, Mg* m) : LA(b, m) {} virtual void s0(); };\nvoid* f(void*, const void*, const Cd& b, Mg* m) { return new LB(b, m); }',ba=['C0','C1','C2'])
Q4=HV+'extern "C" double fabs(double); static inline bool okf(int f) { return (f & 0x7f800000) != 0x7f800000; } struct Qt { hkV v; @{d4} hkBool ok(@{pa}) const; @{l4} };\n'
L4=['float l4() const { const V4 z = {0,0,0,0}; V4 m = vec_madd(v.q, v.q, z); m = vec_add(m, vec_sld(m, m, 8)); m = vec_add(m, vec_sld(m, m, 4)); V4 r = m; return *(float*)&r; }','float l4() const { const V4 z = {0,0,0,0}; V4 m = vec_madd(v.q, v.q, z); m = vec_add(m, vec_sld(m, m, 8)); m = vec_add(m, vec_sld(m, m, 4)); union { V4 q; float f[4]; } r; r.q = m; return r.f[0]; }']
F('00c8af54','._ZNK2Qt2okEv',Q4.replace('@{d4}','hkBool o4() const __asm__("fn_00c8e20c");').replace('@{pa}','')+'hkBool Qt::ok() const { @{b} }',l4=L4,b=['const hkBool k = o4(); const float d = __builtin_fabsf(l4() - 1.0f); return k && d < 0.001f;','const bool k = o4(); const float d = __builtin_fabsf(l4() - 1.0f); return k && d < 0.001f;','const hkBool k = o4(); const float d = __builtin_fabsf(l4() - 1.0f); if (k) return d < 0.001f; return false;'])
F('00c8e268','._ZNK2Qt2okEf',Q4.replace('@{d4}','').replace('@{pa}','float e')+'hkBool Qt::ok(float e) const { const int* p = (const int*)&v; @{b} }',l4=L4,b=['for (int i = 0; i < 4; i++) if (!okf(p[i])) return false; return __builtin_fabsf(l4() - 1.0f) < e;','for (int i = 0; i < 4; i++) if (!okf(p[i])) return false; const float d = __builtin_fabsf(l4() - 1.0f); if (d < e) return true; return false;'])
F('00d8c3b4','._ZNK2CT1gER3hkV',HV+TF+' struct Sh : hkReferencedObject { '+O_(14)+' virtual void x(hkV& o) const; }; struct CT { u32 z[6]; const Sh* m_24; u32 y; Tf m_32; void g(hkV& o) const; }; static inline void tp(hkV& o, const Tf& t, const hkV& v) { @{t} }\nvoid CT::g(hkV& o) const { @{b} }',t=['V4 x = vec_splat(v.q, 0), y = vec_splat(v.q, 1), w = vec_splat(v.q, 2); V4 a = vec_madd(x, t.c[0].q, t.c[3].q); a = vec_madd(y, t.c[1].q, a); o.q = vec_madd(w, t.c[2].q, a);','V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, t.c[3].q); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); o.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a);'],b=['const Tf& t = m_32; const Sh* s = m_24; s->x(o); hkV& p = o; tp(p, t, p);','const Tf& t = m_32; m_24->x(*(hkV*)(void*)&o); tp(o, t, o);'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
