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

F('00e3c5f8','._Z1fRK2CiS1_','struct Is { u8 z[32]; u16 m_32; }; struct Bd { u32 z[50]; Is* m_200; }; struct Ci { void* v; Bd* a; Bd* b; };\nstatic inline int ix(const Bd* b) { return b->m_200->m_32; }\nhkBool f(const Ci& x, const Ci& y) { @{b} }',b=['@{t} a = x.a->m_200->m_32; @{t} b = y.a->m_200->m_32; if (a < b) return true; if (a == b) return x.b->m_200->m_32 < y.b->m_200->m_32; return false;','@{t} a = x.a->m_200->m_32; @{t} b = y.a->m_200->m_32; if (a < b) return true; if (a == b) { if (x.b->m_200->m_32 < y.b->m_200->m_32) return true; } return false;','@{t} a = x.a->m_200->m_32; @{t} b = y.a->m_200->m_32; return a < b || (a == b && x.b->m_200->m_32 < y.b->m_200->m_32);'],t=['u16','int','u32'])
D[-1]=(D[-1][0],D[-1][1],D[-1][2].replace('static inline int ix(const Bd* b) { return b->m_200->m_32; }\n',''),D[-1][3],D[-1][4])

F('00c95134','._ZNK2CM1sEv','struct CC { int gs() const __asm__("fn_00c92bb8"); }; struct Tt { u16 z[4]; @{st} sz; u16 y; }; extern const struct TT { Tt t[40]; } g_01557528; struct EB8 { u8 v; operator int() const { return v; } }; struct CM { const char* n; const CC* m_4; u32 z; u8 m_12; EB8 m_13; int s() const; };\nint CM::s() const { @{b} }',st=['short','u16'],b=['if (m_13 == 24 || m_13 == 31) { return -1; } else if (m_13 == 25) { return m_4->gs(); } else { return (short)g_01557528.t[m_13].sz; }'])
for r in ('hkV& b','hkV* b'):
    F('00d8d348','._ZNK2CT1gEPvR3hkV' if '&' in r else '._ZNK2CT1gEPvP3hkV',HV+'struct O { '+VF('o',15)+' virtual void x(void* a, hkV@{rt} b); }; struct CT : hkReferencedObject { u32 z[4]; O* m_24; u32 y; hkV m_32; void g(void* a, '+r+') const; };\nvoid CT::g(void* a, '+r+') const { m_24->x(a, @{ps}); @{x} }',rt=['&','*'],ps=['b','*b','&b'],x=['b[0].q = vec_add(b[0].q, m_32.q);','hkV& c = *b; c.q = vec_add(c.q, m_32.q);'] if '*' in r else ['b.q = vec_add(b.q, m_32.q);','hkV& c = b; c.q = vec_add(c.q, m_32.q);'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
