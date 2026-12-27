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
IXS=['for (int i = 0; i < a.getSize(); i++) { if ((@{ct})a[i] == (@{ct})e) return i; } return -1;','const int n = a.getSize(); for (int i = 0; i < n; i++) { if ((@{ct})a[i] == (@{ct})e) return i; } return -1;','int i = 0; for (; i < a.getSize(); i++) { if ((@{ct})a[i] == (@{ct})e) goto k; } i = -1; k: return i;']
RMS=['a.m_size--; a.m_data[i] = a.m_data[a.m_size];','const int n = --a.m_size; a.m_data[i] = a.m_data[n];']
for a,fn,o in (('00dd3808','fn_00c922e8',12),('00f54ba4','fn_01057224',2)):
    F(a,'._ZN2CL1rEPv','extern "C" void '+fn+'(void* p); struct CL { u32 z[%d]; hkArray<void*> m_a; void r(void* p); }; static inline int ix(const hkArray<void*>& a, void* @{cr} e) { @{x} } static inline void rm(hkArray<void*>& a, int i) { @{m} }\nvoid CL::r(void* p) { @{r} '%o+fn+'(p); }',ct=['int','void*'],cr=['','const&'],x=IXS,m=RMS,r=['rm(m_a, ix(m_a, p));','int i = ix(m_a, p); rm(m_a, i);','hkArray<void*>& a = m_a; int i = 0; for (; i < a.m_size; i++) { if ((@{ct})a[i] == (@{ct})p) goto k; } i = -1; k: rm(a, i);','hkArray<void*>& a = m_a; int j = -1; for (int i = 0; i < a.m_size; i++) { if ((@{ct})a[i] == (@{ct})p) { j = i; break; } } rm(a, j);'])
F('00e70550','._ZN2SI1rEP2Ac','struct Ac { u32 z[3]; void* m_12; }; struct SI { u32 z[9]; u32 a : 8; u32 b : 2; u32 b2 : 2; u32 c : 2; u32 d : 18; u32 y[4]; hkArray<Ac*> m_56; void r(Ac* e); }; \nvoid SI::r(Ac* e) { hkArray<Ac*>& a = m_56; @{r} e->m_12 = 0; b = 1; c = 1; }',ct=['int','Ac*'],r=['int j = -1; for (int i = 0; i < a.m_size; i++) { if ((@{ct})a[i] == (@{ct})e) { j = i; break; } } a[j] = 0;','int i = 0; for (; i < a.m_size; i++) { if ((@{ct})a[i] == (@{ct})e) goto k; } i = -1; k: a[i] = 0;'])
AGH='struct Mg; struct C0 : hkReferencedObject { Mg* m_8; C0(Mg* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct Cd { const char* m_0; };'
F('00db2458','._Z1fPvPKvRK2CdP2Mg',AGH+'struct A3 { void* d; int n; int c; A3() : d(0), n(0), c(0x80000000) {} }; extern "C" void fn_00e7c0b8(A3& a); struct LA : C0 { const void* m_12; A3 m_16; LA(const Cd& b, Mg* m) : C0(m) { m_12 = b.m_0; fn_00e7c0b8(m_16); } virtual void s0(); }; struct LB : LA { LB(const Cd& b, Mg* m) : LA(b, m) {} virtual void s0(); }; struct LC : LB { LC(const Cd& b, Mg* m) : LB(b, m) {} virtual void s0(); }; struct LD : LC { LD(const Cd& b, Mg* m) : LC(b, m) {} virtual void s0(); };\nvoid* f(void*, const void*, const Cd& b, Mg* m) { @{r} }',r=['return new LC(b, m);','return new LD(b, m);','LB* p = new LB(b, m); return p;','C0* p = new LB(b, m); return p;'])
Q4=HV+'struct Qt { hkV v; hkBool o4() const __asm__("fn_00c8e20c"); hkBool ok() const; float l4() const { const V4 z = {0,0,0,0}; V4 m = vec_madd(v.q, v.q, z); m = vec_add(m, vec_sld(m, m, 8)); m = vec_add(m, vec_sld(m, m, 4)); union { V4 q; float f[4]; } r; r.q = m; return r.f[0]; } };\n'
F('00c8af54','._ZNK2Qt2okEv',Q4+'hkBool Qt::ok() const { @{b} }',b=['const Qt& t = *this; const bool k = t.o4(); const float d = __builtin_fabsf(t.l4() - 1.0f); return k && d < 0.001f;','const bool k = o4(); const float o = 1.0f; const float d = __builtin_fabsf(l4() - o); return k && d < 0.001f;','const bool k = o4(); const float d = __builtin_fabsf(l4() - 1.0f); if (!k) return false; return d < 0.001f;','const bool k = o4(); const float d = __builtin_fabsf(l4() - 1.0f); bool r = false; if (k && d < 0.001f) r = true; return r;','const bool k = o4(); const float d = __builtin_fabsf(l4() - 1.0f); return (k ? d < 0.001f : false);','const bool k = o4(); const float d = l4() - 1.0f; const float e = __builtin_fabsf(d); const bool q = e < 0.001f; return k && q;'])
FN='struct B1 { hkBool m; B1& operator=(bool b) { m = b; return *this; } }; struct CF_ { void* m_112; void* m_4; void* m_8; void* m_12; void* m_16; void* m_20; void* m_24; void* m_28; void* m_32; void* m_36; void* m_40; void* m_44; hkBool m_48, m_49, m_50; @{ex} CF_() @{c} }; struct Ds { void rg(const CF_& f, int a, int b) __asm__("fn_00d7ad00"); };\n'
for a,f,k in (('00e741a4',('00e7a0f0','00e7a0c4','00e740a8','00e74008','00e73fdc','00e73fb0','00e74868'),8),('00e7a458',('00e7a0f0','00e7a0c4','00e7a144','00e7a024','00e79ff8','00e79fcc','00e7a1f8'),9)):
    F(a,'._Z1fR2Ds',''.join('extern "C" void fn_%s();'%x for x in f)+FN+'void f(Ds& d) { CF_ s; @{pre} '+' '.join('s.%s = (void*)fn_%s;'%x for x in zip(('m_112','m_4','m_24','m_28','m_32','m_36','m_44'),f))+' @{po} d.rg(s, -1, %d); }'%k,ex=['','u32 y[3];'],c=['{}',': m_112(0), m_4(0), m_8(0), m_12(0), m_16(0), m_20(0), m_24(0), m_28(0), m_32(0), m_36(0), m_40(0), m_44(0) {}'],pre=['','s.m_48 = true; s.m_49 = false; s.m_50 = false;'],po=['s.m_8 = 0; s.m_12 = 0; s.m_16 = 0; s.m_20 = 0; s.m_40 = 0; s.m_48 = true; s.m_49 = false; s.m_50 = false;','s.m_20 = 0; s.m_40 = 0; s.m_8 = 0; s.m_12 = 0; s.m_16 = 0; s.m_48 = true; s.m_49 = false; s.m_50 = false;','s.m_48 = true; s.m_49 = false; s.m_50 = false; s.m_20 = 0; s.m_40 = 0; s.m_8 = 0; s.m_12 = 0; s.m_16 = 0;'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
