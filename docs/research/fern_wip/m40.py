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
CI='extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Md { u32 m_0; u16 m_4; short m_6; void in() @{md} }; struct En; struct Dt; struct CI : hkReferencedObject { void* m_8; hkReferencedObject* m_12; void* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; u8 m_28; hkBool m_29, m_30; u8 y; @{ms} CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p); virtual ~CI(); };\nCI::CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p) @{il} { @{b} fn_00c924ac(); m_20->addReference(); if (m_24) m_24->addReference(); m_12->addReference(); fn_00c918a4(); }'
R=random.Random(4)
st=['m_12 = d;','m_28 = p;','m_29 = true;','m_8 = 0;','m_30 = false;','m_32.in();','m_20 = a;','m_24 = b;','m_52 = -16;','m_16 = 0;','m_40 = 0;','m_44 = 0;','m_48 = 0;']
bs=[]
for a,m in (('00de9d0c','C2'),('00dea024','C1')):
    F(a,'._ZN2CI%sEP18hkReferencedObjectS1_S1_h'%m,CI,ms=['Md m_32; void* m_40; void* m_44; void* m_48; int m_52;'],md=['{ m_4 = 0; m_6 = -32768; m_0 = 0; }','{ m_0 = 0; m_4 = 0; m_6 = -32768; }'],il=[''],b=bs)
OT='struct Sy { u32 z[9]; hkReferencedObject* m_36; }; struct En { u32 z[2]; Sy* m_8; }; struct CI { u32 z[5]; hkReferencedObject* m_20[2]; En* ot() const { return (En*)(*(const u32*)&m_20[0] ^ *(const u32*)&m_20[1]); } '
F('00de9f58','._ZN2CI1fEv',OT+'En* o2(int i) const { return (En*)(@{o}); } void f(); };\nvoid CI::f() { for (int i = 0; i < 2; i++) { if (!m_20[i]) { En* e = @{e}; if (e && e->m_8) { m_20[i] = e->m_8->m_36; m_20[i]->addReference(); } } } }',o=['(u32)m_20[i] ^ (u32)m_20[1 - i]','(u32)m_20[0] ^ (u32)m_20[1] ^ (u32)m_20[i]'],e=['ot()','o2(i)'])
F('00de9f58','._ZN2CI1fEv',OT+'void f(); };\nvoid CI::f() { @{b} }',b=['if (!m_20[0]) { En* e = ot(); if (e && e->m_8) { m_20[0] = e->m_8->m_36; m_20[0]->addReference(); } } if (m_20[1] == 0) { En* e = ot(); if (e != 0) { if (e->m_8 != 0) { m_20[1] = e->m_8->m_36; m_20[1]->addReference(); } } }','hkReferencedObject** p = m_20; if (!p[0]) { En* e = ot(); if (e && e->m_8) { p[0] = e->m_8->m_36; p[0]->addReference(); } } if (!p[1]) { En* e = ot(); if (e && e->m_8) { p[1] = e->m_8->m_36; p[1]->addReference(); } }'])
F('00e02e80','._ZN2SP1pERK2Tf',AAB.replace('hkV c[4];','hkV c[4]; void operator=(const Tf& o) { @{s} }')+' struct SP { u32 z[2]; Wd* m_8; u32 y; const Sh* m_16; u32 w[35]; Tf m_160; void sb(const Aa& a) __asm__("fn_00e02198"); void p(const Tf& t); };\nvoid SP::p(const Tf& t) { m_160 = t; @{b} }',s=['c[0].q = o.c[0].q; c[1].q = o.c[1].q; c[2].q = o.c[2].q; c[3].q = o.c[3].q;','c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; c[3] = o.c[3];','for (int i = 0; i < 4; i++) c[i] = o.c[i];','V4* d = &c[0].q; const V4* s = &o.c[0].q; d[0] = s[0]; d[1] = s[1]; d[2] = s[2]; d[3] = s[3];','hkV* d = c; const hkV* s = o.c; for (int i = 0; i < 4; i++) d[i].q = s[i].q;'],b=['Aa b; if (m_8) { m_16->x(@{t}, m_8->m_116->m_32 * 0.5f, b); sb(b); }'],t=['t','(const Tf&)t.c','(const Tf&)t.c[0]'])
for a,p in (('00de514c',0),):
    pass
CMP='struct Cl { u32 z[3]; int m_12; s8 m_16; u8 y[149]; u16 m_166; }; '
F('00e514f8','._ZN2CF1cERK2CdS2_','struct Cl { u8 z[166]; u16 m_166; }; struct Cd { u8 z[16]; signed char m_16; Cl* g() const { return (Cl*)((char*)this + m_16); } }; struct RO : hkReferencedObject { static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 35)); b->m_memSizeAndFlags = (u16)n; return b; } }; @{mg} struct RM : @{ba} { void* m_12; Cl* m_16; Cl* m_20; @{ty} m_24; RM(void* w, Cl* a, Cl* b) : @{ba}(1) { m_12 = w; m_16 = a; m_20 = b; @{m} } virtual void q0(); }; struct CF { u32 z[2]; void* m_8; RM* c(const Cd& a, const Cd& b); };\nRM* CF::c(const Cd& a, const Cd& b) { @{b} }'.replace('ERK2ClS2_','ERK2CdS2_'),mg=['struct CM : RO { int m_8; CM(int t) : m_8(t) {} virtual void c0(); }; struct C2 : CM { C2(int t) : CM(t) {} virtual void c1(); };'],ba=['CM','C2'],ty=['u16'],m=['m_24 = a->m_166 < b->m_166 ? a->m_166 : b->m_166;','const u16 x = a->m_166, y = b->m_166; m_24 = x < y ? x : y;'],b=['return new RM(m_8, a.g(), b.g());','Cl* x = a.g(); Cl* y = b.g(); return new RM(m_8, x, y);'])
F('00e52cec','._ZNK2SM1gER2Ar',AR('u16','','@{s}')+' struct SM { u32 z[8]; hkArray<u8> m_32; void g(Ar& o) const; };\nvoid SM::g(Ar& o) const { for (int i = 0; i < m_32.getSize(); i++) { if (m_32[i] != 255) o.pb(@{i}); } }',s=PB,i=['i','(u16)i'])
F('00f026c8','._ZNK2PF1wER2Oa','struct Oa { void wf(float f) __asm__("fn_00ca08f8"); void wi(int i) __asm__("fn_00c9fc28"); void wa(const void* p, int n) __asm__("fn_00c9f170"); void wc(signed char c) __asm__("fn_00c9f0d0"); }; struct PF { u32 z[4]; float m_16[4]; void* m_32; int m_36; u32 y; signed char m_44; void w(Oa& o) const; };\nvoid PF::w(Oa& o) const { @{a} @{b} o.wc(m_44); }',a=['const float* f = m_16; o.wf(f[0]); o.wf(f[1]); o.wf(f[2]); o.wf(f[3]);','for (int i = 0; i < 4; i++) o.wf(m_16[i]);'],b=['struct Q { void* p; int n; }; const Q& q = *(const Q*)&m_32; o.wi(q.n); o.wa(q.p, q.n);'])
F('00fdf6e4','._ZN2SB1cEv','struct V { '+O_(4)+' virtual int x(); }; struct It { u8 z[17]; hkBool m_17; }; struct El { u32 z[8]; It* m_32; u32 y[3]; }; struct SB { u8 z[2]; u8 m_2; u8 w; u32 y[6]; El* p; int n; V* m_36; void c(); };\nvoid SB::c() { @{b} }',b=['if (m_36->x()) { m_2 = 2; return; } for (int i = 0; i < n; i++) { if (p[i].m_32->m_17) { m_2 = 2; return; } } m_2 = 1;','if (m_36->x() == 0) { int i = 0; for (; i < n; i++) if (p[i].m_32->m_17) goto k; m_2 = 1; return; } k: m_2 = 2;'])
F('00fd1d68','._Z1fPKfc','extern "C" { void* fn_01057264(void* t, int n, int c); void fn_01057664(void* s, const char* f, ...); } struct St { char* p; int n; u32 c; St() @{c} St(const St&); ~St(); };\nSt f(const float* v, char c) { St s; @{b} return s; }',c=[': p((char*)fn_01057264(TM, 1, 24)), n(1), c(1) { p[0] = 0; }','{ p = (char*)fn_01057264(TM, 1, 24); n = 1; c = 1; p[0] = 0; }'],b=['fn_01057664(&s, "%f%c%f%c%f", v[0], c, v[1], c, v[2]);'])
F('00d8d030','._ZNK2TS1gERK2TffR2Aa',HV+'struct Tf { hkV c[4]; }; struct Aa { hkV a, b; }; struct Sh { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; struct TS { u32 z[6]; const Sh* m_24; u32 y; hkV m_32; void g(const Tf& t, float r, Aa& o) const; };\nvoid TS::g(const Tf& t, float r, Aa& o) const { @{p} m_24->x(t, r, o); hkV d; { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); d.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); } @{e} }',p=['const hkV& v = m_32;'],e=['o.a.q = vec_add(o.a.q, d.q); o.b.q = vec_add(o.b.q, d.q);','hkV& a = o.a; hkV& b = o.b; a.q = vec_add(a.q, d.q); b.q = vec_add(b.q, d.q);'])
F('00dd5068','._ZN2SM1wEPvi','struct Tr { u32 a, b, c; u32 m_12; }; struct SM; extern "C" void fn_00da39f8(u32 i, void* s, bool k, u32* w); struct SM { u32 z[5]; u8 m_20; u32 y[3]; hkArray<Tr> m_36; u32 x[4]; u8 m_64; void w(void* s, int k); };\nvoid SM::w(void* s, int k) { @{b} m_20 = 1; }',b=['m_64 = k; const bool q = k == 5; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, q, &m_36[i].m_12);','m_64 = k; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, k == 5, &m_36[i].m_12);'])
for a,m in (('00e61da4','C1'),('00e62020','C2')):
    F(a,'._ZN2GD%sE24hkFinishLoadedObjectFlag'%m,'struct AI { u32 a, b; void* m_8; }; struct GD; struct SS { SS(hkFinishLoadedObjectFlag f) __asm__("fn_00e643c8"); u32 z[4]; }; extern "C" { void fn_00e643c8(SS* s, hkFinishLoadedObjectFlag f); void fn_00e551d4(AI* a, void* d); } struct CB : hkReferencedObject { u32 m_8; CB(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {} virtual void c0(); }; struct GD : CB { AI m_12; SS m_24; GD(hkFinishLoadedObjectFlag f); virtual void c0(); };\nGD::GD(hkFinishLoadedObjectFlag f) : CB(f), m_24(f) { }')
def O_(n): return VF('o',n)
TF='struct Tf { hkV c[4]; };'
def AR(el,dcl,pb): return dcl+' struct Ar { '+el+'* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); '+el+'& ex() { if (n == (c & 0x3fffffff)) rs(sizeof('+el+')); '+el+'& r = d[n]; n++; return r; } void pb(const '+el+'& v) { if (n == (c & 0x3fffffff)) rs(sizeof('+el+')); '+pb+' } };'
PB=['d[n] = v; n++;','d[n++] = v;']
DL=' void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, %d); } '
AC='struct Ca { char* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (@{q}) { @{r} } } };'
R2=['const int c2 = o * 2; rr(k < c2 ? c2 : k, 1);','const int c2 = 2 * o; rr(k > c2 ? k : c2, 1);']
import random
CI='extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Md { u32 m_0; u16 m_4; short m_6; u32 y[3]; int m_20; Md() @{md} }; struct En; struct Dt; struct CI : hkReferencedObject { void* m_8; hkReferencedObject* m_12; void* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; u8 m_28; hkBool m_29, m_30; u8 y; @{ms} CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p); virtual ~CI(); };\nCI::CI(hkReferencedObject* a, hkReferencedObject* b, hkReferencedObject* d, u8 p) @{il} { @{b} fn_00c924ac(); m_20->addReference(); if (m_24) m_24->addReference(); m_12->addReference(); fn_00c918a4(); }'
R=random.Random(4)
st=['m_12 = d;','m_28 = p;','m_29 = true;','m_8 = 0;','m_30 = false;','m_20 = a;','m_24 = b;','m_52 = -16;','m_16 = 0;','m_40 = 0;','m_44 = 0;','m_48 = 0;']
for i in range(400):
    k=list(st)
    if i%4: 
        for q in range(R.randint(1,3)):
            x=k.pop(R.randrange(len(k))); k.insert(R.randrange(len(k)+1),x)
    elif i: R.shuffle(k)
    bs.append(' '.join(k))
st=['m_12 = d;','m_28 = p;','m_29 = true;','m_8 = 0;','m_30 = false;','m_32.in();','m_20 = a;','m_24 = b;','m_52 = -16;','m_16 = 0;','m_40 = 0;','m_44 = 0;','m_48 = 0;']
R=random.Random(9); bs=[' '.join(st)]
for i in range(500):
    k=list(st)
    for q in range(R.randint(1,5)):
        x=k.pop(R.randrange(len(k))); k.insert(R.randrange(len(k)+1),x)
    bs.append(' '.join(k))
for a,m in (('00de9d0c','C2'),('00dea024','C1')):
    F(a,'._ZN2CI%sEP18hkReferencedObjectS1_S1_h'%m,CI,ms=['Md m_32; void* m_40; void* m_44; void* m_48; int m_52;'],md=['{ m_4 = 0; m_6 = -32768; m_0 = 0; }','{ m_0 = 0; m_4 = 0; m_6 = -32768; }'],il=[''],b=bs)
for a,m in (('00e61da4','C1'),('00e62020','C2')):
    F(a,'._ZN2GD%sE24hkFinishLoadedObjectFlag'%m,'struct CB; extern "C" { void fn_00e551d4(struct AI* a, void* d); } struct AI { u32 a, b; void* m_8; AI(hkFinishLoadedObjectFlag f) { if (f.m_finishing) fn_00e551d4(this, m_8); } }; struct SS { SS(hkFinishLoadedObjectFlag f) __asm__("fn_00e643c8"); u32 z[4]; }; struct CB : hkReferencedObject { u32 m_8; CB(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {} virtual void c0(); }; struct GD : CB { AI m_12; SS m_24; GD(hkFinishLoadedObjectFlag f); virtual void c0(); };\nGD::GD(hkFinishLoadedObjectFlag f) : CB(f), m_12(f), m_24(f) { @{b} }',b=['if (f.m_finishing) fn_00e551d4(&m_12, this);'])
F('00f026c8','._ZNK2PF1wER2Oa','struct Oa { void wf(float f) __asm__("fn_00ca08f8"); void wi(int i) __asm__("fn_00c9fc28"); void wa(const void* p, @{t} n) __asm__("fn_00c9f170"); void wc(signed char c) __asm__("fn_00c9f0d0"); }; struct Q { void* p; int n; }; struct PF { u32 z[4]; float m_16[4]; Q m_32; u32 y; signed char m_44; void w(Oa& o) const; };\nvoid PF::w(Oa& o) const { const float* f = m_16; o.wf(f[0]); o.wf(f[1]); o.wf(f[2]); o.wf(f[3]); const Q& q = m_32; @{b} o.wc(m_44); }',t=['int','long'],b=['o.wi(q.n); o.wa(q.p, q.n);','o.wi(q.n); const int n = q.n; o.wa(q.p, n);','o.wi(q.n); const void* p = q.p; o.wa(p, q.n);','o.wi(q.n); const int n = q.n; const void* p = q.p; o.wa(p, n);'])
F('00fd1d68','._Z1fPKfc','extern "C" { void* fn_01057264(void* t, int n, int c); void fn_01057664(void* s, const char* f, ...); } struct St { char* p; int n; u32 c; @{sc} St(const St&); ~St(); };\nSt f(const V3& v, @{ct} c) { @{b} }'.replace('\nSt f(const V3& v','struct V3 { float x, y, z; };\nSt f(const float* v'),ct=['char'],sc=['St() { p = (char*)fn_01057264(TM, 1, 24); n = 1; c = 1; p[0] = 0; }','St() { char* q = (char*)fn_01057264(TM, 1, 24); p = q; c = 1; n = 1; q[0] = 0; }'],b=['St s; fn_01057664(&s, "%f%c%f%c%f", v[0], c, v[1], c, v[2]); return s;','const int k = c; St s; fn_01057664(&s, "%f%c%f%c%f", v[0], k, v[1], k, v[2]); return s;','const int k = c; St s; const float z = v[2], x = v[0], y = v[1]; fn_01057664(&s, "%f%c%f%c%f", x, k, y, k, z); return s;'])
F('00d8d030','._ZNK2TS1gERK2TffR2Aa',HV+'struct Tf { hkV c[4]; }; struct Aa { hkV a, b; }; struct Sh { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; struct TS { u32 z[6]; const Sh* m_24; u32 y; hkV m_32; void g(const Tf& t, float r, Aa& o) const; }; static inline void rt(hkV& d, const Tf& t, const hkV& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); d.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); }\nvoid TS::g(const Tf& t, float r, Aa& o) const { @{p} @{x} @{e} }',p=['const hkV& v = m_32;'],x=['m_24->x(*(const Tf*)(const void*)&t, r, *(Aa*)(void*)&o);','m_24->x(*(const Tf*)&t.c[0], r, *(Aa*)&o.a);'],e=['hkV d; rt(d, t, v); o.a.q = vec_add(o.a.q, d.q); o.b.q = vec_add(o.b.q, d.q);','hkV d; rt(d, t, v); hkV& a = o.a; a.q = vec_add(a.q, d.q); hkV& b = o.b; b.q = vec_add(b.q, d.q);'])
F('00dd5068','._ZN2SM1wEPvi','struct Tr { u32 a, b, c; u32 m_12; }; extern "C" void fn_00da39f8(u32 i, void* s, @{bt} k, u32* w); struct SM { u32 z[5]; u8 m_20; u32 y[3]; hkArray<Tr> m_36; u32 x[4]; u8 m_64; void w(void* s, @{kt} k); };\nvoid SM::w(void* s, @{kt} k) { @{b} m_20 = 1; }'.replace('._ZN2SM1wEPvi','x'),bt=['bool','int','u32'],kt=['int'],b=['m_64 = k; const bool q = k == 5; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, q, &m_36[i].m_12);','m_64 = k; const @{bt} q = !(k ^ 5); for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, q, &m_36[i].m_12);','m_64 = k; const @{bt} q = k == 5 ? 1 : 0; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, q, &m_36[i].m_12);','m_64 = k; @{bt} q = 1; if (k != 5) q = 0; for (int i = 0; i < m_36.getSize(); i++) fn_00da39f8(i, s, q, &m_36[i].m_12);'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
