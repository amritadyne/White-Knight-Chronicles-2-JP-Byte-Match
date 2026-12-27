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
MB_='struct M3 { hkV a, b, c; }; extern "C" void fn_00cc1854(M3& o, const M3& a); struct BM { u32 z[4]; M3 m_16; u32 y[32]; hkV m_192; void g(M3& o) const; }; static inline void sd(M3& o, float x, float y, float w) { @{s} }\nvoid BM::g(M3& o) const { hkV t; %s sd(o, 1.0f / t(0), 1.0f / t(1), 1.0f / t(2)); %s }'
SD=['hkV& a = o.a; hkV& c = o.c; hkV& b = o.b; a.zero(); b.zero(); c.zero(); a(0) = x; b(1) = y; c(2) = w;','o.a.zero(); o.b.zero(); o.c.zero(); o.a(0) = x; o.b(1) = y; o.c(2) = w;','hkV& c = o.c; hkV& b = o.b; hkV& a = o.a; a.zero(); b.zero(); c.zero(); a(0) = x; b(1) = y; c(2) = w;','const V4 z = {0,0,0,0}; hkV& c = o.c; hkV& b = o.b; hkV& a = o.a; a.q = z; b.q = z; c.q = z; a(0) = x; b(1) = y; c(2) = w;','const V4 z = {0,0,0,0}; hkV* p = &o.a; p[0].q = z; p[1].q = z; p[2].q = z; p[0](0) = x; p[1](1) = y; p[2](2) = w;']
F('00dfdb6c','._ZNK2BM1gER2M3',HV+'extern const hkV g_015571b0; '+MB_%('t.q = @{ab};','fn_00cc1854(o, m_16);'),s=SD,ab=['vec_max(m_192.q, g_015571b0.q)','vec_max(g_015571b0.q, m_192.q)'])
F('00dfd564','._ZNK2BM1gER2M3',HV+SPL+'extern const float g_0141e160[]; '+MB_%('@{ab};',''),s=SD,ab=['t.q = vec_max(spl(g_0141e160[6]), m_192.q)','V4 e = spl(g_0141e160[6]); V4 d = m_192.q; t.q = vec_max(e, d)','V4 d = m_192.q; t.q = vec_max(spl(g_0141e160[6]), d)','hkV e; e.q = spl(g_0141e160[6]); t.q = vec_max(e.q, m_192.q)'])
F('00e53208','._ZNK2SC1iEv','struct At { u32 z[8]; }; struct Dy { u8 z[48]; At a[1]; }; struct Ed { u32 z[3]; hkArray<u8> m_12; u32 y[4]; Dy* m_40; }; struct SC { u32 z[3]; At* m_12; u32 y[3]; void* m_28; Ed* m_32; int i() const; };\nstatic inline int ix(const hkArray<u8>& a, int k) { @{x} }\nint SC::i() const { if (!m_28) return 0xffff; return (u16)ix(m_32->m_12, m_12 - m_32->m_40->a); }',x=['for (int n = a.getSize(); --n >= 0;) if (a[n] == k) return n; return -1;','int n = a.getSize(); while (--n >= 0) { if (a[n] == k) break; } return n;','int i; for (i = a.getSize() - 1; i >= 0; i--) { if (a[i] == k) break; } return i;','const u8* d = a.m_data; int i = a.m_size - 1; for (; i >= 0; i--) { if (k == d[i]) break; } return i;','int n = a.getSize(); const u8* p = a.m_data + n; for (n--; n >= 0; n--) { if (*--p == k) break; } return n;'])
F('00dbc134','._ZN2CM1iEPv','struct M0 { hkArray<int> a; void dd(u32 a, void* b) __asm__("fn_00eb4f38"); void cc() __asm__("fn_00e7c0b8"); M0() { cc(); } }; struct M1 : M0 { }; struct Mf : M1 { float m_12; Mf() {} }; struct CM { u32 z[2]; u32 m_8; u8 y[36]; Mf m_48; u8 x[56]; hkBool m_120; u8 w; u16 m_122; void i(void* p); };\nvoid CM::i(void* p) { m_48.dd(m_8, p); m_120 = 0; new (&m_48) Mf; m_122 = 25; m_48.m_12 = 0; }')
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
