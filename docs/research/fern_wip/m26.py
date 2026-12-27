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
IXS=['for (int i = 0; i < a.getSize(); i++) { if (a[i] == e) return i; } return -1;','const int n = a.getSize(); for (int i = 0; i < n; i++) { void* x = a[i]; if (x == e) return i; } return -1;','const int n = a.getSize(); void* const* d = a.m_data; for (int i = 0; i < n; i++) { if (d[i] == e) return i; } return -1;','const int n = a.getSize(); void* const* d = a.m_data; for (int i = 0; i < n; i++) { if (e == d[i]) return i; } return -1;','const int n = a.getSize(); for (int i = 0; n > i; i++) { if ((u32)a.m_data[i] == (u32)e) return i; } return -1;']
RMS=['a.m_size--; a.m_data[i] = a.m_data[a.m_size];','const int n = --a.m_size; void** d = a.m_data; d[i] = d[n];','const int n = --a.m_size; void** d = a.m_data + i; *d = a.m_data[n];','a.m_size--; void** d = a.m_data; d[i] = d[a.m_size];']
RT=['void*','void* const&','u32']
for a,fn,o in (('00dd3808','fn_00c922e8',12),('00f54ba4','fn_01057224',2)):
    F(a,'._ZN2CL1rEPv','extern "C" void '+fn+'(void* p); struct CL { u32 z[%d]; hkArray<void*> m_a; void r(void* p); }; static inline int ix(const hkArray<void*>& a, @{rt} e_) { void* const e = (void*)e_; @{x} } static inline void rm(hkArray<void*>& a, int i) { @{m} }\nvoid CL::r(void* p) { @{r} '%o+fn+'(p); }',x=IXS,m=RMS,r=['rm(m_a, ix(m_a, (@{rt})p));'],rt=['void*'])
F('00e70550','._ZN2SI1rEP2Ac','struct Ac { u32 z[3]; void* m_12; }; struct SI { u32 z[9]; u32 a : 8; u32 b : 2; u32 b2 : 2; u32 c : 2; u32 d : 18; u32 y[4]; hkArray<void*> m_56; void r(Ac* e); }; static inline int ix(const hkArray<void*>& a, void* e) { @{x} }\nvoid SI::r(Ac* e) { m_56[ix(m_56, e)] = 0; e->m_12 = 0; b = 1; c = 1; }',x=IXS)
F('00f2af20','._ZN2PM1rEPv','struct PM { u32 z[13]; hkArray<void*> m_52; hkBool r(void* p); }; static inline int ix(const hkArray<void*>& a, void* e) { @{x} } static inline void rm(hkArray<void*>& a, int i) { @{m} }\nhkBool PM::r(void* p) { @{b} }',x=IXS,m=RMS,b=['if (!p) return false; int i = ix(m_52, p); if (i < 0) return false; rm(m_52, i); return true;','if (p) { int i = ix(m_52, p); if (i >= 0) { rm(m_52, i); return true; } } return false;'])
F('00f5ba90','._ZNK2AN1nEff','struct At { float t; u32 v; }; struct Tk { u32 z; At* m_4; int m_8; }; struct AN { u32 z[3]; float m_12; u32 y[3]; Tk** m_28; int m_32; u32 n(float t, float d) const; };\nu32 AN::n(float t, float d) const { const float e = t + d; float w = -3.40282e+38f; if (e > m_12) w = e - m_12; @{t} n = 0; for (int i = 0; i < m_32; i++) { const Tk& k = *m_28[i]; for (int j = 0; j < k.m_8; j++) { const float x = k.m_4[j].t; if ((t <= x && x < e) || w > x) n++; } } return n; }',t=['u32','int'])
FA='extern "C" double fabs(double); static inline float fab(float x) { return __builtin_fabsf(x); }\n'
Q4=HV+FA+'static inline bool okf(int f) { return (f & 0x7f800000) != 0x7f800000; } struct Qt { hkV v; @{d4} hkBool ok(@{pa}) const; float l4() const { const V4 z = {0,0,0,0}; V4 m = vec_madd(v.q, v.q, z); m = vec_add(m, vec_sld(m, m, 8)); m = vec_add(m, vec_sld(m, m, 4)); hkV r; r.q = m; return r(0); } };\n'
F('00c8af54','._ZNK2Qt2okEv',Q4.replace('@{d4}','hkBool o4() const __asm__("fn_00c8e20c");').replace('@{pa}','')+'hkBool Qt::ok() const { @{b} }',b=['return o4() && fab(l4() - 1.0f) < 0.001f;','const float d = fab(l4() - 1.0f); return o4() && d < 0.001f;','if (o4()) { return fab(l4() - 1.0f) < 0.001f; } return false;'])
F('00c8e268','._ZNK2Qt2okEf',Q4.replace('@{d4}','').replace('@{pa}','float e')+'hkBool Qt::ok(float e) const { const int* p = (const int*)&v; @{b} }',b=['if (!okf(p[0]) || !okf(p[1]) || !okf(p[2]) || !okf(p[3])) return false; return fab(l4() - 1.0f) < e;','if (okf(p[0]) && okf(p[1]) && okf(p[2]) && okf(p[3])) return fab(l4() - 1.0f) < e; return false;','for (int i = 0; i < 4; i++) if (!okf(p[i])) return false; return fab(l4() - 1.0f) < e;'])
WR='struct Wr : hkReferencedObject { '+O_(1)+' virtual int wr(const char* s, int n); virtual void fl(); }; extern "C" int fn_00c86adc(const char* s); struct Os { u32 z[2]; Wr* m_8; Os& pf(float f); };\n'
F('00ca24fc','._Z1fR2Os',WR+'Os& f(Os& o) { @{b} return o; }',b=['const char* s = "\\r\\n"; o.m_8->wr(s, fn_00c86adc(s)); o.m_8->fl();'])
F('00ca2ee0','._ZN2Os2pfEf',WR+'extern "C" int fn_00c87090(char* b, int n, const char* f, ...);\nOs& Os::pf(float f) { char b[10024]; fn_00c87090(b, 10024, "%f", f); m_8->wr(b, fn_00c86adc(b)); return *this; }')
F('00cf23bc','._ZN2TR1aEPviS0_','struct P3 { void* a; int b; void* c; }; struct Ar { P3* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); P3& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(P3)); @{e} } void pb(const P3& p) { if (n == (c & 0x3fffffff)) rs(sizeof(P3)); @{pb} } }; struct Df { u32 z[16]; Ar m_64; }; struct TR { u32 z[2]; Df* m_8; void a(void* a, int b, void* c); };\nvoid TR::a(void* a, int b, void* c) { @{b} }',e=['P3& r = d[n]; n++; return r;','n++; return d[n - 1];'],pb=['d[n] = p; n++;','d[n++] = p;'],b=['P3& p = m_8->m_64.ex(); p.a = a; p.b = b; p.c = c;','P3& p = m_8->m_64.ex(); p.a = a; p.c = c; p.b = b;','P3 p; p.a = a; p.b = b; p.c = c; m_8->m_64.pb(p);'])
F('00d8c3b4','._ZNK2CT1gER3hkV',HV+TF+' struct Sh : hkReferencedObject { '+O_(14)+' virtual void x(hkV& o) const; }; struct CT { u32 z[6]; const Sh* m_24; u32 y; Tf m_32; void g(hkV& o) const; }; static inline void tp(hkV& o, const Tf& t, const hkV& v) { @{t} }\nvoid CT::g(hkV& o) const { @{b} }',t=['V4 n = v.q; V4 x = vec_splat(n, 0), y = vec_splat(n, 1), w = vec_splat(n, 2); V4 a = vec_madd(x, t.c[0].q, t.c[3].q); a = vec_madd(y, t.c[1].q, a); o.q = vec_madd(w, t.c[2].q, a);'],b=['m_24->x(o); tp(o, m_32, o);','const Tf& t = m_32; m_24->x(o); tp(o, t, o);','hkV& p = o; m_24->x(p); tp(o, m_32, o);'])
F('00f5abfc','._ZNK2CL1gER2Ar','struct Ar { void** d; int n; int c; void rs(int k) __asm__("fn_010572f4"); void pb(@{t} v) { if (n == (c & 0x3fffffff)) rs(4); @{s} } }; struct CL { u32 z[4]; void* m_16; void g(Ar& a) const; };\nvoid CL::g(Ar& a) const { @{b} }',t=['void* const&','void*'],s=['d[n++] = v;','const int k = n; d[k] = v; n = k + 1;','int k = n; void** p = d + k; n = k + 1; *p = v;'],b=['a.pb(m_16);','void* p = m_16; a.pb(p);'])
AGH='struct Mg; struct CA : hkReferencedObject { Mg* m_8; CA(Mg* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { @{nw} } virtual void a0(); }; struct Cd { const char* m_0; };'
NW=['hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b;','CA* b = static_cast<CA*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b;']
F('00db250c','._Z1fPvPKvRK2CdP2Mg',AGH+'struct A3 { void* d; int n; int c; A3() : d(0), n(0), c(0x80000000) {} }; extern "C" void fn_00e7c0b8(A3& a); struct LA : CA { const void* m_12; A3 m_16; LA(const Cd& b, Mg* m) : CA(m) { @{b} } virtual void s0(); };\nvoid* f(void*, const void*, const Cd& b, Mg* m) { return new LA(b, m); }',nw=NW,b=['m_12 = b.m_0; fn_00e7c0b8(m_16);'])
for a,fl in (('00dba35c',0),('00db9f2c',1)):
    F(a,'._Z1fRK2CdS1_PKvP2Mg',AGH+'extern "C" void fn_00ede078(const void* v, void* o); struct ST : CA { u16 m_12; u32 m_16[4]; ST(const Cd& a, const Cd& b, Mg* m) : CA(m) { m_12 = 0xffff; fn_00ede078(@{p}.m_0 + 32, m_16); } virtual void s0(); }; struct SU : ST { SU(const Cd& a, const Cd& b, Mg* m) : ST(a, b, m) {} virtual void s0(); };\nvoid* f(const Cd& a, const Cd& b, const void*, Mg* m) { return new @{n}(a, b, m); }',nw=NW,p=['ab'[1-fl]],n=[('ST','SU')[fl]])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
