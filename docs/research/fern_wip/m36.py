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
def AR(el,dcl,pb): return dcl+' struct Ar { '+el+'* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); '+el+'& ex() { if (n == (c & 0x3fffffff)) rs(sizeof('+el+')); '+el+'& r = d[n]; n++; return r; } void pb(const '+el+'& v) { if (n == (c & 0x3fffffff)) rs(sizeof('+el+')); '+pb+' } };'
PB=['d[n] = v; n++;','d[n++] = v;']
RL='static inline int ix(const hkArray<void*>& a, void* p) { for (int i = 0; i < a.m_size; i++) { if ((int)a[i] == (int)p) return i; } return -1; } static inline void rm(hkArray<void*>& a, int i) { a.m_size--; a.m_data[i] = a.m_data[a.m_size]; } '
AGH='struct Mg; struct C0 : hkReferencedObject { Mg* m_8; C0(Mg* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1 : C0 { C1(Mg* m) : C0(m) {} virtual void a1(); }; struct Cd { const char* m_0; }; struct A3 { void* d; int n; int c; A3() : d(0), n(0), c(0x80000000) {} };'
DL=' void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, %d); } '
AC='struct Ca { char* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (@{q}) { @{r} } } };'
R2=['const int c2 = o * 2; rr(k < c2 ? c2 : k, 1);','const int c2 = 2 * o; rr(k > c2 ? k : c2, 1);']
import itertools
for a,fl in (('00dafae0',0),('00dafa18',1)):
    F(a,'._Z1fPvPKvRK2CdP2Mg',HV+AGH+'extern "C" void fn_00e7c0b8(A3& a); struct LA : @{ba} { const void* m_12; hkV m_16, m_32; A3 m_48; LA(const Cd& b, Mg* m) : @{ba}(m) { @{b} } virtual void s0(); }; struct LB : LA { LB(const Cd& b, Mg* m) : LA(b, m) {} virtual void s0(); }; struct LC : LB { LC(const Cd& b, Mg* m) : LB(b, m) {} virtual void s0(); };\nvoid* f(void*, const void*, const Cd& b, Mg* m) { return new @{n}(b, m); }',ba=['C0','C1'],b=['m_12 = b.m_0; m_32.zero(); m_16.zero(); fn_00e7c0b8(m_48);','m_12 = b.m_0; const V4 z = {0,0,0,0}; m_32.q = z; m_16.q = z; fn_00e7c0b8(m_48);','const void* k = b.m_0; m_32.zero(); m_12 = k; m_16.zero(); fn_00e7c0b8(m_48);','m_12 = b.m_0; m_16.zero(); m_32.zero(); fn_00e7c0b8(m_48);'],n=[['LA'],['LB','LC']][fl])
F('00fd3b04','._ZN2TR1mEPKPK2TIPKPKv','struct TI { u32 z[3]; const void* m_12; }; struct TR { '+O_(4)+' virtual void x(const void* k, const void* v); void r(const TI* t, const void* v) { if (t->m_12) x(t->m_12, v); } void m(const TI* const* a, const void* const* b); };\nvoid TR::m(const TI* const* a, const void* const* b) { @{b} }',b=['const TI* const* p = a; const void* const* q = b; while (*p && *q) { r(*p, *q); p++; q++; }','for (int i = 0; a[i] && b[i]; i++) r(a[i], b[i]);','for (; *a != 0 && *b != 0; ++a, ++b) r(*a, *b);','while (*a) { if (!*b) break; r(*a, *b); a++; b++; }'])
F('00c87dd8','._Z1fPKci','extern "C" { int fn_00bc8710(const char* s); void* fn_00c8fe78(void* t, int n, int c); void fn_00bc8af0(void* d, const void* s, u32 n); }\nchar* f(const char* s, int m) { @{a} char* d = (char*)fn_00c8fe78(TM, n + 1, 23); if (n) fn_00bc8af0(d, s, n); d[n] = 0; return d; }',a=['const int l = fn_00bc8710(s); int n = l; if (l > m) n = m;','const int l = fn_00bc8710(s); const int n = l < m ? l : m;','const int l = fn_00bc8710(s); const int n = m < l ? m : l;','const int l = fn_00bc8710(s); const int n = l > m ? m : l;'])
F('00d21c40','._ZN2Sc1sEPKc','extern "C" { int fn_00c86adc(const char*); void fn_00c86fcc(char* d, const char* s); } '+AC+' struct Ss : Ca { void st(const char* t) { const int n = fn_00c86adc(t) + 1; rv(n); this->n = n; fn_00c86fcc(d, t); } }; struct SB { u32 z[3]; Ss m_12; }; struct Sc { u32 z[3]; Ss m_12; void s(const char* t); };\nvoid Sc::s(const char* t) { @{b} }',q=['o < k','k > o'],r=R2,b=['m_12.st(t);','Ss& q = m_12; const int n = fn_00c86adc(t) + 1; q.rv(n); q.n = n; fn_00c86fcc(q.d, t);'])
F('00f3f534','._ZN2AC1sEb','struct CL { u32 a; }; extern "C" { void fn_00df31f0(void* e, CL* l); void fn_00df2b08(void* e, CL* l); } struct Et { u32 z[2]; void* m_8; }; struct AC { u32 z[2]; CL m_8; u8 m_12; u8 y[3]; Et* m_16; @{g} void s(@{bt} b); };\nvoid AC::s(@{bt} b) { if (@{c}) { @{b} } }'.replace('sEb','sEb'),bt=['bool'],g=['bool g() const { return (m_12 >> 2) & 1; }','bool g() const { return (m_12 & 4) != 0; }'],c=['b != g()','g() != b'],b=['if (b) { if (m_16 && m_16->m_8) fn_00df31f0(m_16, &m_8); m_12 |= 4; } else { if (m_16 && m_16->m_8) fn_00df2b08(m_16, &m_8); m_12 &= ~4; }','if (m_16 && m_16->m_8) { if (!b) fn_00df2b08(m_16, &m_8); else fn_00df31f0(m_16, &m_8); } if (!b) m_12 &= ~4; else m_12 |= 4;','Et* e = m_16; if (e && e->m_8) { if (b) fn_00df31f0(e, &m_8); else fn_00df2b08(e, &m_8); } m_12 = b ? m_12 | 4 : m_12 & ~4;'])
CI='extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Md { u32 m_0; u16 m_4; short m_6; u32 y[3]; int m_20; Md() @{md} }; struct En; struct Dt; struct CI : hkReferencedObject { void* m_8; hkReferencedObject* m_12; void* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; u8 m_28; hkBool m_29, m_30; u8 y; @{ms} CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p); virtual ~CI(); };\nCI::CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p) @{il} { @{b} fn_00c924ac(); m_20->addReference(); if (m_24) m_24->addReference(); m_12->addReference(); fn_00c918a4(); }'
import random
R=random.Random(4)
st=['m_12 = d;','m_28 = p;','m_29 = true;','m_8 = 0;','m_30 = false;','@M','m_20 = a;','m_24 = b;','m_52 = -16;','m_16 = 0;','m_40 = 0;','m_44 = 0;','m_48 = 0;']
bs=[]
for i in range(300):
    k=list(st)
    if i%3: 
        for q in range(R.randint(1,4)):
            x=k.pop(R.randrange(len(k))); k.insert(R.randrange(len(k)+1),x)
    elif i: R.shuffle(k)
    bs.append(' '.join(k).replace('@M','m_32 = 0; m_36 = 0; m_38 = -32768;'))
for a,m in (('00de9d0c','C2'),('00dea024','C1')):
    F(a,'._ZN2CI%sEP18hkReferencedObjectS1_S1_h'%m,CI,ms=['u32 m_32; u16 m_36; short m_38; void* m_40; void* m_44; void* m_48; int m_52;'],md=['{}'],il=[''],b=bs)
F('00de9f58','._ZN2CI1fEv','struct Sy { u32 z[9]; hkReferencedObject* m_36; }; struct En { u32 z[2]; Sy* m_8; }; struct CI { u32 z[5]; hkReferencedObject* m_20; hkReferencedObject* m_24; En* ot(hkReferencedObject* e) const { return (En*)((u32)e ^ (u32)m_20 ^ (u32)m_24); } void f(); };\nvoid CI::f() { @{b} }',b=['if (!m_20) { En* e = ot(m_20); if (e && e->m_8) { m_20 = e->m_8->m_36; m_20->addReference(); } } if (!m_24) { En* e = ot(m_24); if (e && e->m_8) { m_24 = e->m_8->m_36; m_24->addReference(); } }','if (!m_20) { En* e = (En*)((u32)m_20 ^ (u32)m_24); if (e && e->m_8) { hkReferencedObject* q = e->m_8->m_36; m_20 = q; q->addReference(); } } if (!m_24) { En* e = (En*)((u32)m_24 ^ (u32)m_20); if (e && e->m_8) { hkReferencedObject* q = e->m_8->m_36; m_24 = q; q->addReference(); } }'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
