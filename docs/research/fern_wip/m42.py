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
SC='struct SC { '+O_(6)+' virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T> static inline void sa(SC* c, const char* nm, const hkArray<T>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T), s); } }'
AC='struct Ca { char* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (@{q}) { @{r} } } };'
R2=['const int c2 = o * 2; rr(k < c2 ? c2 : k, 1);','const int c2 = 2 * o; rr(k > c2 ? k : c2, 1);']
RM=['const int n = --a.m_size; for (int j = i; j < n; j++) a.m_data[j] = a.m_data[j + 1];','a.m_size--; for (int j = i; j < a.m_size; j++) a.m_data[j] = a.m_data[j + 1];','a.m_size--; for (int j = i; j < a.m_size; ++j) { a[j] = a[j + 1]; }']
BD=HV+'struct Bd { u8 z[416]; hkV m_416; void w(float f) __asm__("fn_00df68f0"); void rr() __asm__("fn_00c922e8"); }; struct SO { u32 z[8]; hkArray<Bd*> m_32; Bd* r(int i); void q(); }; static inline void rc(hkArray<Bd*>& a, int i) { @{m} } static inline float g3(const hkV& v) { @{g} }\n'
G3=['hkV t; t.q = vec_splat(v.q, 3); return t(0);','union { V4 q; float f[4]; } t; t.q = vec_splat(v.q, 3); return t.f[0];']
AAB=HV+TF+' struct Aa { hkV a, b; }; struct Sh { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; struct Ci { u32 z[8]; float m_32; }; struct Wd { u32 z[29]; const Ci* m_116; };'
DL=' void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, %d); } '
CI='extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Md { u32 m_0; u16 m_4; short m_6; Md() @{md} }; struct En; struct Dt; struct CI : hkReferencedObject { void* m_8; hkReferencedObject* m_12; void* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; u8 m_28; hkBool m_29, m_30; u8 y; @{ms} CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p); virtual ~CI(); };\nCI::CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p) @{il} { @{b} fn_00c924ac(); m_20->addReference(); if (m_24) m_24->addReference(); m_12->addReference(); fn_00c918a4(); }'
import random
R=random.Random(11); bs=[]
st=['m_12 = d;','m_28 = p;','m_29 = true;','m_8 = 0;','m_30 = false;','m_32.in();','m_20 = a;','m_24 = b;','m_52 = -16;','m_16 = 0;','m_40 = 0;','m_44 = 0;','m_48 = 0;']
for i in range(500):
    k=list(st)
    for q in range(R.randint(1,4) if i else 0):
        x=k.pop(R.randrange(len(k))); k.insert(R.randrange(len(k)+1),x)
    bs.append(' '.join(k))
for a,m in (('00de9d0c','C2'),('00dea024','C1')):
    F(a,'._ZN2CI%sEP18hkReferencedObjectS1_S1_h'%m,CI,ms=['Md m_32; void* m_40; void* m_44; void* m_48; int m_52;'],md=['{ m_4 = 0; m_6 = -32768; m_0 = 0; }','{ m_0 = 0; m_4 = 0; m_6 = -32768; }','{ m_6 = -32768; m_0 = 0; m_4 = 0; }'],il=[''],b=bs)
F('00d8d030','._ZNK2TS1gERK2TffR2Aa',HV+'struct Tf { hkV c[4]; }; struct Aa { hkV a, b; }; struct Sh { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; struct TS { u32 z[6]; const Sh* m_24; u32 y; hkV m_32; void g(const Tf& t, float r, Aa& o) const; }; static inline void rt(hkV& d, const Tf& t, const hkV& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); d.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); }\nvoid TS::g(const Tf& t, float r, Aa& o) const { const hkV& v = m_32; @{x} hkV d; rt(d, @{t}, v); hkV& a = o.a; a.q = vec_add(a.q, d.q); hkV& b = o.b; b.q = vec_add(b.q, d.q); }',t=['t','*(const Tf*)t.c'],x=['const Sh* s = m_24; s->x(t, r, *(Aa*)&o.a);','const Sh* s = m_24; const Tf& u = t; s->x(u, r, *(Aa*)&o.a);','const Sh* s = m_24; const Tf* u = &t; s->x(*u, r, *(Aa*)&o.a);','const Sh* s = m_24; s->x((const Tf&)t.c, r, (Aa&)o.a);'])
DA=['static inline u32 nz(int x) { return x != 0; }']
F('00dd5068','._ZN2SM1wEPvi','struct Tr { u32 a, b, c; u32 m_12; }; extern "C" void fn_00da39f8(u32 i, void* s, u32 k, u32* w); struct SM { u32 z[5]; u8 m_20; u32 y[3]; hkArray<Tr> m_36; u32 x[4]; u8 m_64; void w(void* s, int k); };\nvoid SM::w(void* s, int k) { m_64 = k; const @{bt} q = @{q}; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, @{cc}, &m_36[i].m_12); m_20 = 1; }',cc=['q','(u32)q'],bt=['bool','int','u32','u8'],q=['k != 5','(k ^ 5) != 0','k - 5 ? 1 : 0'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
