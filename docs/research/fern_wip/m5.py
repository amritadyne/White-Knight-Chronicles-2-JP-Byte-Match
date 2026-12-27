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

F('00e22c80','._ZN2SM1tEv','struct SM : hkReferencedObject { u32 z[4]; float m_24, m_28, m_32, m_36; float t(); };\nstatic inline float ab(float a) { return @{fa}; } static inline float mn(float a, float b) { return @{m}; }\nfloat SM::t() { @{k} if (m_32 != -1.0f) { if (@{c}) m_32 = m_24; } if (m_32 == -1.0f) return m_24; return mn(@{ar}); }',fa=['__builtin_fabsf(a)','(float)__builtin_fabs(a)','__fabsf(a)'],k=['','const float ca = m_36;'],c=['m_36 > ab(m_32 - m_24)','ab(m_32 - m_24) < m_36','!(ab(m_32 - m_24) >= m_36)','!(m_36 <= ab(m_32 - m_24))','ab(m_24 - m_32) < m_36'],ar=['m_24, m_32','m_32, m_24'],m=['(float)__fsel(a - b, b, a)','(float)__fsel(b - a, a, b)'])
F('00e79290','._Z1fP2EnS0_PvS1_S1_','struct En { u8 z[11]; u8 m_11; u32 y; u32 m_16; }; extern "C" void fn_00e7b0b0(void* e, @{a1} b, @{a2} c, @{a3} d); \nvoid f(En* x, @{t1} e, @{t2} b, void* c, void* d) { if (!(e->m_11 & 32)) fn_00e7b0b0(&e->m_16, e, b, d); }',a1=['void*','En*','En&'],a2=['void*'],a3=['void*'],t1=['En*'],t2=['void*'])
D.pop()
for sg in ('@{t1} e, int b, void* c, void* d',):
    F('00e79290','._Z1fP2EnR2EniPvS3_','')
    D.pop()
F('00e79290','._Z1fPvP2EnjjS_','struct En { u8 z[11]; u8 m_11; u32 y; u32 m_16; }; @{h} \nvoid f(void* x, En* e, unsigned long b, unsigned long c, void* d) { if (!(e->m_11 & 32)) @{k}; }'.replace('unsigned long b, unsigned long c','u32 b, u32 c'),h=['extern "C" void fn_00e7b0b0(void* e, En* q, u32 b, void* d);'],k=['fn_00e7b0b0(&e->m_16, e, b, d)'])
for a,fs in (('00e73f0c','00e7a0f0 00e7a0c4 00e74868 00e740a8 00e74008 00e73fdc 00e73fb0'),('00e75368','00e7a0f0 00e7a0c4 00e765a0 00e754bc 00e7541c 00e753f0 00e753c4'),('00e79f70','00e7a0f0 00e7a0c4 00e7a1f8 00e7a144 00e7a024 00e79ff8 00e79fcc')):
    f=['(void*)fn_'+x for x in fs.split()]
    F(a,'._Z1fP2FT','extern "C" { '+' '.join('void fn_%s();'%x for x in fs.split())+' } struct FT { void* f[12]; hkBool m_48; };\nvoid f(FT* t) { @{pp} }',pp=['@{i0} @{i1} @{z1} @{i2} @{z2} @{ii} @{z3}'],i0=['t->f[0] = %s; t->m_48 = true;'%f[0],'t->m_48 = true; t->f[0] = %s;'%f[0]],i1=['t->f[11] = %s;'%f[2]],i2=['t->f[6] = %s; t->f[7] = %s; t->f[8] = %s; t->f[9] = %s;'%tuple(f[3:7])],ii=['t->f[1] = %s;'%f[1]],z1=['t->f[5] = 0;','t->f[10] = 0;',''],z2=['','t->f[5] = 0;','t->f[10] = 0;'],z3=['t->f[10] = 0; t->f[2] = 0; t->f[3] = 0; t->f[4] = 0; t->f[5] = 0;','t->f[10] = 0; t->f[2] = 0; t->f[3] = 0; t->f[4] = 0;','t->f[10] = 0; t->f[4] = 0; t->f[3] = 0; t->f[2] = 0;','t->f[2] = 0; t->f[3] = 0; t->f[4] = 0;','t->f[4] = 0; t->f[3] = 0; t->f[2] = 0; t->f[10] = 0;','t->f[2] = t->f[3] = t->f[4] = 0;'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
