from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
HKn=HKV.replace('hkBool(bool b) { m_bool = b; }','hkBool(bool b) @{_hb} @{_ha}'); O1=dict(O1,_hb=['{ m_bool = b; }',': m_bool(b) {}'],_ha=['','void operator=(bool b) { m_bool = b; }'])
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W:
    go('00e20a18','._ZN2BBD1Ev','''struct La { virtual ~La() @{l1} virtual void a0(); virtual void a1(); }; struct Lb { virtual ~Lb() @{l1} virtual void b0(); virtual void b1(); }; struct Lc { virtual ~Lc() @{l1} virtual void c0(); };
struct BB : hkReferencedObject, La, Lb, Lc { int m_20; hkReferencedObject* m_ph[6]; int m_48, m_52; hkArray<void*> m_a; virtual ~BB(); '''+VF('q',6)+''' };
BB::~BB() { @{B} }''',dict(O1,l1=['{}'],B=['for (int i = 0; i < 6; i++) { if (m_ph[i]) { m_ph[i]->removeReference(); m_ph[i] = 0; } }','for (int i = 0; i < 6; i++) { if (m_ph[i] != 0) { m_ph[i]->removeReference(); m_ph[i] = 0; } }']),T,both('._ZN2BBD1Ev','00e20b80'),hk=HKn)
if '2' in W:
    go('00e6cef0','._ZN2CPD1Ev','''struct Ow : hkReferencedObject { @{os} @{ow} virtual void o0(); @{od} }; struct Ag : hkReferencedObject { '''+VF('g',4)+''' virtual void cleanup(Ow& o); };
struct Ph : hkReferencedObject { virtual ~Ph() __asm__("fn_00e029c0"); virtual void p0(); }; struct SPh : Ph { u32 z[82]; virtual ~SPh() {} virtual void p1(); };
struct Det { Ag* m_a; void* m_b; };
struct CP : SPh { hkArray<Det> m_d; virtual ~CP(); virtual void p2(); };
CP::~CP() { @{B} }''',dict(O1,os=['u32 pd[4];','','int a, b, c, d;'],ow=['','Ow() {}'],od=['virtual ~Ow() {}','virtual ~Ow() { }  int zz;'],B=['Ow o; for (int i = m_d.m_size - 1; i >= 0; i--) m_d[i].m_a->cleanup(o); m_d.m_size = 0;','Ow o; hkArray<Det>& d = m_d; for (int i = d.m_size - 1; i >= 0; i--) d[i].m_a->cleanup(o); d.m_size = 0;','Ow o; for (int i = m_d.getSize() - 1; i >= 0; --i) { Ag* a = m_d[i].m_a; a->cleanup(o); } m_d.m_size = 0;','Ow o; for (int i = m_d.getSize() - 1; i >= 0; --i) { Det& a = m_d[i]; a.m_a->cleanup(o); } m_d.m_size = 0;']),T,both('._ZN2CPD1Ev','00e6d028'),hk=HKn)
if '3' in W:
    go('00e5ced0','._ZN2BKC1EP2CD','''struct RI { int a, b; }; struct CD : hkReferencedObject { u32 m_ud; CD() @{cu} '''+VF('g',6)+''' virtual void gri(@{bt} w, RI& o) const; };
struct At { u16 m_type; @{ac} }; struct Br : At { void* f; CD* d; @{bc} void init(CD* d) __asm__("fn_00e551d4"); };
struct BK : CD { struct Ats { Br m_b; @{as_} } m_at; CD* m_d; u16 m_s, m_r; float m_l; hkBool m_36, m_37; BK(CD* d); virtual void bk(); };
BK::BK(CD* d) @{I} { @{B} }''',dict(O1,bt=['bool','hkBool8','int'][::2],cu=['{ m_ud = 0; }',': m_ud(0) {}'],ac=['At(int t) : m_type(t) {}','At(int t) { m_type = t; }'],bc=['Br() : At(1) {}'],as_=['','Ats() {}'],I=['',': m_d(d)',': m_d(d), m_l(10.0f), m_36(false), m_37(false)',': m_d(d), m_36(false), m_37(false)'],
      B=['@{B1} @{B2} RI i; @{B3} m_s = i.a; m_r = i.b; m_at.m_b.init(this);'],B1=['m_l = 10.0f; m_37 = false; m_d = d; m_36 = false;','m_d = d; m_l = 10.0f; m_36 = false; m_37 = false;','m_l = 10.0f; m_36 = false; m_37 = false;','m_l = 10.0f;','','m_l = 10.0f; m_36 = false; m_37 = false; m_d = d;'],B2=['m_d->addReference();','d->addReference();'],B3=['m_d->gri(1, i);']),T,both('._ZN2BKC1EP2CD','00e5d038'),hk=HKn)

if '4' in W:
    go('00e6d168','._Z1fPvR4Pair',"""struct Col; struct Hd { u32 id; s8 type; s8 off; void* own() const { return (char*)this + off; } };
struct Pt { virtual ~Pt(); @{vv} virtual void add(Col* c); }; struct Col { const void* s; u32 k; const void* m; const void* p; s8 off; s8 pd[3]; Hd bp; void* own() const { return (char*)this + off; } };
struct Pair { Hd* a; Hd* b; };
@{H}
void f(void* t, Pair& p) { @{B} }""",dict(vv=[' '.join('virtual void s%d();'%i for i in range(n)) for n in (6,7)],H=['static inline Pt* gp(Hd* h) { Col* c = static_cast<Col*>(h->own()); if (h->type == 2) return static_cast<Pt*>(c->own()); return 0; }','static inline Col* gc(Hd* h) { return static_cast<Col*>(h->own()); }\nstatic inline Pt* gp(Hd* h) { return static_cast<Pt*>(gc(h)->own()); }'],
 B=['if (p.a->type == 2) { gp(p.a)->add(static_cast<Col*>(p.b->own())); } if (p.b->type == 2) { gp(p.b)->add(static_cast<Col*>(p.a->own())); }','if (p.a->type == 2) { Pt* q = gp(p.a); Col* c = static_cast<Col*>(p.b->own()); q->add(c); } if (p.b->type == 2) { Pt* q = gp(p.b); Col* c = static_cast<Col*>(p.a->own()); q->add(c); }','if (p.a->type == 2) { Col* c = static_cast<Col*>(p.b->own()); Pt* q = gp(p.a); q->add(c); } if (p.b->type == 2) { Col* c = static_cast<Col*>(p.a->own()); Pt* q = gp(p.b); q->add(c); }','if (p.a->type == 2) { Col* k = static_cast<Col*>(p.a->own()); Col* c = static_cast<Col*>(p.b->own()); Pt* q = static_cast<Pt*>(k->own()); q->add(c); } if (p.b->type == 2) { Col* k = static_cast<Col*>(p.b->own()); Col* c = static_cast<Col*>(p.a->own()); Pt* q = static_cast<Pt*>(k->own()); q->add(c); }',
 'Col* a = static_cast<Col*>(p.a->own()); Col* b = static_cast<Col*>(p.b->own()); if (p.a->type == 2) { static_cast<Pt*>(a->own())->add(b); } if (p.b->type == 2) { static_cast<Pt*>(b->own())->add(a); }']),T,[],hk='')
