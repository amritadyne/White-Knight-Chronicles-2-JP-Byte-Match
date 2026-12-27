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
AAB=HV+TF+' struct Aa { hkV a, b; }; struct Sh { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; struct Ci { u32 z[8]; float m_32; }; struct Wd { u32 z[29]; const Ci* m_116; };'
import random
CI='extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Md { u32 m_0; u16 m_4; short m_6; u32 y[3]; int m_20; void in() @{md} }; struct En; struct Dt; struct CI : hkReferencedObject { void* m_8; hkReferencedObject* m_12; void* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; u8 m_28; hkBool m_29, m_30; u8 y; @{ms} CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p); virtual ~CI(); };\nCI::CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p) @{il} { @{b} fn_00c924ac(); m_20->addReference(); if (m_24) m_24->addReference(); m_12->addReference(); fn_00c918a4(); }'
R=random.Random(4)
st=['m_12 = d;','m_28 = p;','m_29 = true;','m_8 = 0;','m_30 = false;','m_32.in();','m_20 = a;','m_24 = b;','m_52 = -16;','m_16 = 0;','m_40 = 0;','m_44 = 0;','m_48 = 0;']
bs=[]
for i in range(400):
    k=list(st)
    if i%4: 
        for q in range(R.randint(1,3)):
            x=k.pop(R.randrange(len(k))); k.insert(R.randrange(len(k)+1),x)
    elif i: R.shuffle(k)
    bs.append(' '.join(k))
bs=[' '.join(st)]+bs
for a,m in (('00de9d0c','C2'),('00dea024','C1')):
    F(a,'._ZN2CI%sEP18hkReferencedObjectS1_S1_h'%m,CI,ms=['Md m_32; void* m_40; void* m_44; void* m_48; int m_52;'],md=['{ m_6 = -32768; m_0 = 0; m_4 = 0; }','{ m_0 = 0; m_4 = 0; m_6 = -32768; }','{ m_4 = 0; m_6 = -32768; m_0 = 0; }'],il=['',': m_12(d)'],b=bs)
OT='struct Sy { u32 z[9]; hkReferencedObject* m_36; }; struct En { u32 z[2]; Sy* m_8; }; struct CI { u32 z[5]; hkReferencedObject* m_20; hkReferencedObject* m_24; En* ot() const { return (En*)(*(const u32*)&m_20 ^ *(const u32*)&m_24); } '
F('00de9f58','._ZN2CI1fEv',OT+'void fx(hkReferencedObject*& p) { if (@{c}) { En* e = ot(); if (e && e->m_8) { p = e->m_8->m_36; p->addReference(); } } } void f(); };\nvoid CI::f() { fx(m_20); fx(m_24); }',c=['!p','p == 0','unlikely(!p)'])
F('00de9f58','._ZN2CI1fEv',OT+'void f(); };\nvoid CI::f() { if (!m_20) { En* e = ot(); if (e && e->m_8) { m_20 = e->m_8->m_36; m_20->addReference(); } } @{b} }',b=['if (unlikely(!m_24)) { En* e = ot(); if (e && e->m_8) { m_24 = e->m_8->m_36; m_24->addReference(); } }','if (m_24) return; En* e = ot(); if (e && e->m_8) { m_24 = e->m_8->m_36; m_24->addReference(); }','if (m_24) return; En* e = ot(); if (!e || !e->m_8) return; m_24 = e->m_8->m_36; m_24->addReference();'])
TS=[]
for r in ('t.c[%d].q','(*t_).c[%d].q'):
    TS.append(' '.join('u.c[%d].q = %s;'%(i,r%i) for i in range(4)))
F('00e02e80','._ZN2SP1pERK2Tf',AAB+' static inline void st(Tf& u, const Tf& t) { @{s} } struct SP { u32 z[2]; Wd* m_8; u32 y; const Sh* m_16; u32 w[35]; Tf m_160; void sb(const Aa& a) __asm__("fn_00e02198"); void p(const Tf& t); };\nvoid SP::p(const Tf& t) { @{t} @{b} }',s=[TS[0],'u.c[0] = t.c[0]; u.c[1] = t.c[1]; u.c[2] = t.c[2]; u.c[3] = t.c[3];','const hkV& a = t.c[0]; const hkV& b = t.c[1]; const hkV& c = t.c[2]; const hkV& d = t.c[3]; u.c[0] = a; u.c[1] = b; u.c[2] = c; u.c[3] = d;'],t=['st(m_160, t);','Tf& u = m_160; st(u, t);'],b=['Aa b; if (m_8) { m_16->x(t, m_8->m_116->m_32 * 0.5f, b); sb(b); }','Aa b; if (m_8) { const Tf& w = t; m_16->x(w, 0.5f * m_8->m_116->m_32, b); sb(b); }'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
