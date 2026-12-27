from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W:
    go('00d173d8','._ZN2BRC1EPK2BEPK2CR','''struct BE { const char* a; const char* b; }; struct CR; struct PP { const BE* p; @{pc} }; struct Mp { @{mz} @{mc} void ins(const char* k, const char* v) __asm__("fn_01056a84"); };
struct CC : hkReferencedObject { u32 z[6]; CC(const CR* n) __asm__("fn_00cee8ac"); virtual void c0(); }; struct BR : CC { hkArray<void*> m_32; Mp m_44; @{pd} Mp m_60; BR(const BE* l, const CR* n); virtual void r0(); };
BR::BR(@{lt} l, const CR* n) : CC(n), m_44(l), m_60(l) { @{L} }''',dict(O1,lt=['const BE*'],mz=['u32 z[4];','u32 z[3];'],pd=['','u32 pd;'],pc=['','PP() {} PP(const BE* l) : p(l) {}'],mc=['void ct(PP p) __asm__("fn_01056a94"); Mp(const BE* l) { PP p; p.p = l; ct(p); }','void ct(PP p) __asm__("fn_01056a94"); Mp(const PP& l) { ct(l); }','void ct(PP p) __asm__("fn_01056a94"); Mp(PP l) { ct(l); }'],
     L=['if (l) { @{M} }','if (l != 0) @{M}'],M=['while (l->a) { @{X} l++; }','for (; l->a; l++) { @{X} }','for (const BE* p = l; p->a; p++) { @{Y} }','for (int i = 0; l[i].a; i++) { @{Z} }','for (int i = 0; l[i].a; i++) { const BE* p = &l[i]; @{Y} }','for (; l->a != 0; ) { const BE* p = l; l++; @{Y} }','for (; l->a != 0; ) { const BE* p = l++; @{Y} }','for (; l->a; l++) { const char* a = l->a; const char* b = l->b; m_44.ins(a, b); m_60.ins(b, a); }','{ const BE* q = l; while (q->a) { @{W} q++; } }'],
     X=['m_44.ins(l->a, l->b); m_60.ins(l->b, l->a);'],Y=['m_44.ins(p->a, p->b); m_60.ins(p->b, p->a);'],Z=['m_44.ins(l[i].a, l[i].b); m_60.ins(l[i].b, l[i].a);'],W=['m_44.ins(q->a, q->b); m_60.ins(q->b, q->a);'])
     ,T,both('._ZN2BRC1EPK2BEPK2CR','00d174d8'),hk=HKV)
if '2' in W:
    go('00e5f7e8','._ZN2CDD1Ev','''struct CI { u32 z[16]; hkReferencedObject* a; hkReferencedObject* b; hkReferencedObject* c; u32 p; }; struct CCD : hkReferencedObject { u32 z[4]; virtual ~CCD() {} virtual void x(); };
struct CD : CCD { @{ar} m_i; virtual ~CD(); virtual void y(); };
CD::~CD() { @{F} }''',dict(O1,ar=['hkArray<CI>'],F=['for (int i = 0; i < m_i.getSize(); i++) { @{R} }','int i = 0; while (i < m_i.getSize()) { @{R} ++i; }','int i; for (i = 0; i < m_i.getSize(); ++i) { @{R} }','hkArray<CI>& q = m_i; for (int i = 0; i < q.m_size; i++) { @{R2} }'],R=['CI& c = m_i[i]; if (c.a) c.a->removeReference(); if (c.b) c.b->removeReference(); if (c.c) c.c->removeReference();','if (m_i[i].a) m_i[i].a->removeReference(); if (m_i[i].b) m_i[i].b->removeReference(); if (m_i[i].c) m_i[i].c->removeReference();','rr(m_i[i].a); rr(m_i[i].b); rr(m_i[i].c);','rr(m_i.m_data[i].a); rr(m_i.m_data[i].b); rr(m_i.m_data[i].c);'],R2=['if (q[i].a) q[i].a->removeReference(); if (q[i].b) q[i].b->removeReference(); if (q[i].c) q[i].c->removeReference();','rr(q[i].a); rr(q[i].b); rr(q[i].c);']),T,both('._ZN2CDD1Ev','00e5f918'),hk=HKV+'static inline void rr(const hkReferencedObject* p) { if (p) p->removeReference(); }\n')
