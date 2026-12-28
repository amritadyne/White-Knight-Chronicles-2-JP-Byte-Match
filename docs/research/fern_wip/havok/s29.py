import sys,os,re
from so import *
w=sys.argv[1]
t=open(os.environ['S']+'/qout/hk3_00db4e78.cpp').read() if os.path.exists(os.environ['S']+'/qout/hk3_00db4e78.cpp') else open('/home/user/land/src/game/hk3_00db4e78.cpp').read()
t=t[t.index('template <class T, int N> struct Ai'):t.index('Oa::Oa(')]
s=open(os.environ['S']+'/s28.py').read()
H0=s[s.index("H=r'''")+6:s.index("'''\nPRE")]
def cut(a,b): i=H0.index(a); return H0[i:H0.index(b,i)]
AX='''template <class T> struct Ax : AB { T* d; int n; int c;
  Ax() : d(0), n(0), c(0x80000000) {} ~Ax() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  Ax(T* p, int m, int k) : d(p), n(m), c(0x80000000 | k) {} T& eu() { return d[n++]; } T& eu2() { T& r = d[n]; n++; return r; } int cap() const { return c & 0x3fffffff; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } } };
'''
t=AX+t.replace('struct Ai : Ar<T>','struct Ai : Ax<T>').replace('Ai() : Ar<T>','Ai() : Ax<T>')
G=cut('struct HV {','struct HB {')
pass
t=t.replace('struct Cb {','struct HMs; struct Cb {').replace('const void* m_8; const Cb* m_12;','const HMs* m_8; const Cb* m_12;').replace('Cb(const Cb* p) : m_8(p->m_8), m_12(p) {}','<CBC> void ss(const Sh* s, u32 k) { m_0 = s; m_4 = k; }')
SPH='''
struct HS : Sh { virtual ~HS() {} };
struct HSr : HS { virtual ~HSr() {} };
struct HCx : HSr { virtual ~HCx() {} };
struct HSp : HCx { float radius; u32 pad[3]; HSp(float r) __asm__("fn_00d93058"); virtual ~HSp() {} };
struct HMu : HS { int n; int z[3]; HV s[8]; };
static inline void sp3(HMs& ms, const HMs& o, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, ms.tf.col(0).v, zz); y = vec_madd(y, ms.tf.col(1).v, x); z = vec_madd(z, ms.tf.col(2).v, y); <S3> }
'''
B='Oa::Oa(const Cb& a, const Cb& b, const In& i, void* m) : Ag(m) { <P0> <SC> <RV> <O1> <BD> <LP> { <PP> <BO> <WS> <E> <P2> }<WE> }'
O=dict(CBC=['Cb(const Cb* p, const HMs* m) { m_12 = p; m_8 = m; }'],P0=['const HMu* s = static_cast<const HMu*>(a.m_0);'],SC=['const int nn = s->n;',''],RV=['m_12.rv(nn);','m_12.rv(s->n);'],O1=[''],
 BD=['HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms);','HSp sh(0.0f); HMs ms = *a.m_8; Cb w(&a, &ms);'],LP=['for (int k = 0; k < nn; k++)'],SS=['&sh'],
 E=['Pr& e = m_12.eu(); Ag* g = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_4 = g; e.m_0 = k;','Pr& e = m_12.eu(); e.m_4 = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_0 = k;','Pr& e = m_12.eu2(); e.m_4 = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_0 = k;'],
 S3=['ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z);'])
O['SC']=['const int nn = s->n;']
CL='cf(a.m_0->m_12, b.m_0->m_12, i.m_80)(a, b, i, m)'
SPH+='''static inline Ag* n1(const Ds& d, const Cb& a, const Cb& b, const In& i, void* m) { return d.%s; }
static inline Ag* n2(const Cb& a, const Cb& b, const In& i, void* m) { return i.m_0->%s; }
static inline Ag* n3(const Cb& a, const Cb& b, const In& i, void* m) { const int x = a.m_0->m_12; const int y = b.m_0->m_12; const Ds* d = i.m_0; int t; if (i.m_80) t = d->t1[x][y]; else t = d->t0[x][y]; return d->r[t].f(a, b, i, m); }
static inline Ag* n4(const Cb& a, const Cb& b, const In& i, void* m) { Ds::CF f = i.m_0->cf(a.m_0->m_12, b.m_0->m_12, i.m_80); return f(a, b, i, m); }
static inline Ag* n5(void* m, const In& i, const Cb& b, const Cb& a) { return i.m_0->%s; }
static inline Ag* n6(const Cb* a, const Cb* b, const In* i, void* m) { return i->m_0->cf(a->m_0->m_12, b->m_0->m_12, i->m_80)(*a, *b, *i, m); }
'''%(CL,CL,CL)
O['E']+=['Pr& e = m_12.eu(); Ag* g = %s; e.m_4 = g; e.m_0 = k;'%x for x in ('n1(*i.m_0, w, b, i, m)','n2(w, b, i, m)','n3(w, b, i, m)','n4(w, b, i, m)','n5(m, i, b, w)','n6(&w, &b, &i, m)')]
O['E']+=['Pr& e = m_12.eu(); const Ds::CF f = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80); e.m_4 = f(w, b, i, m); e.m_0 = k;','Pr& e = m_12.eu(); e.m_4 = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m_8); e.m_0 = k;']
O['O1']=['','void* const mm = m;','const In& ii = i;']
O['O1']=['']; O['E']=O['E'][:1]; O['BD']=O['BD'][:1]
O['RV']=['m_12.rv(nn);','m_12.rv(s->n);','m_12.rv(s->gn());','rvs(m_12, nn);','m_12.rv2(nn);','m_12.rv3(nn);','m_12.rv4(nn);']
O['SC']=['const int nn = s->n;','int nn = s->n;','const int nn = s->gn();','']
O['P0']=['const HMu* s = static_cast<const HMu*>(a.m_0);','const HMu& s_ = static_cast<const HMu&>(*a.m_0); const HMu* s = &s_;','const HMu* const s = static_cast<const HMu*>(a.m_0);']
t=t.replace('T& eu() {','void rv2(int k) { if (cap() < k) { int c2 = 2 * cap(); rs(k < c2 ? c2 : k, sizeof(T)); } } void rv3(int k) { const int o = cap(); if (k > o) { int c2 = 2 * o; rs(c2 > k ? c2 : k, sizeof(T)); } } void rv4(const int& k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } } T& eu() {')
SPH=SPH.replace('struct HMu : HS { int n;','struct HMu : HS { int gn() const { return n; } int n;')+'template <class A> static inline void rvs(A& a, int k) { a.rv(k); }\n'
O['LP']=['for (int k = 0; k < nn; k++)','for (int k = 0; k < s->n; k++)']
O.update(PP=['const HV& p = s->s[k];'],P2=[''])
O['LP']=[('for (int k = 0; k < nn; k++)')]
O['XX']=['']
def var(d): return dict(O,**d)
V1=dict(LP=['const HV* q = s->s; for (int k = 0; k < nn; k++)','const HV* q = &s->s[0]; for (int k = 0; k < nn; k++)','int k = 0; const HV* q = s->s; for (; k < nn; k++)'],PP=['const HV& p = *q;','const HV& p = q[k];'],P2=['q++;',''])
O['P0']=O['P0'][:1]; O['SC']=O['SC'][:1]; O['RV']=O['RV'][:1]; O=dict(O,**V1)
O.update(BO=['sp3(ms, *a.m_8, p); sh.radius = ((const float*)&p)[3];','sh.radius = ((const float*)&p)[3]; sp3(ms, *a.m_8, p);'],WS=['w.ss(<SS>, k);','w.m_0 = &sh; w.m_4 = k;','w.m_4 = k; w.m_0 = &sh;'],LP=['for (int k = 0; k < nn; k++)','for (int k = 0; nn > k; k++)','int k = 0; for (; k < nn; k++)'],PP=['const HV& p = s->s[k];','const HV& p = s->gs()[k];','const HV* const sp_ = s->gs(); const HV& p = sp_[k];'],P2=[''])
O['BD']=['HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms);','HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms); const HMs& am = *a.m_8;','HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms); const HV* q = s->gs();']
O['S3']=['ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z);','HV q; q.v = z; ms.tf.t.v = vec_add(o.tf.t.v, q.v); ms.sw.c0.v = vec_add(o.sw.c0.v, q.v); ms.sw.c1.v = vec_add(o.sw.c1.v, q.v);','tps(ms.tf.t, ms.tf, o.tf.t, p); tps(ms.sw.c0, ms.tf, o.sw.c0, p); tps(ms.sw.c1, ms.tf, o.sw.c1, p);']
SPH=SPH.replace('int gn() const','const HV* gs() const { return s; } int gn() const')
SPH=SPH.replace('static inline void sp3','static inline void tps(HV& o, const HTf& m, const HV& t, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zz); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o.v = vec_add(t.v, z); }\nstatic inline void sp3',1)
O['E']=['Pr& e = m_12.eu(); Ag* g = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_4 = g; e.m_0 = k;','Pr* e = &m_12.eu(); e->m_4 = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e->m_0 = k;','Pr& e = m_12.eu(); e.m_4 = n3(w, b, i, m); e.m_0 = k;']
O['S3']=O['S3'][:1]; O['BO']=O['BO'][:1]; O['WS']=O['WS'][:1]; O['E']=O['E'][:1]
O['BD']=['HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms); const HV* q = s->s;','const HV* q = s->s; HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms);']
O['LP']=['for (int k = 0; k < nn; k++)','for (int k = 0; k < nn; k++, q++)','for (int k = 0; k < nn; q++, k++)']; O['PP']=['const HV& p = *q;','const HV& p = q[0];','const HV& p = *q++;','const HV& p = *q; q++;','const HV& p = q[k];']; O['P2']=['','q++;']
O['FX']=['']
O['BD']=['HSp sh(0.0f); HMs ms(*a.m_8); Cb w(&a, &ms);']; O['P2']=['']
O['LP']=['for (int k = 0; k < nn; k++)','for (int k = 0; k != nn; k++)','int k = 0; if (nn > 0) do','for (int k = 0; k < nn; ++k)','for (u32 k = 0; (int)k < nn; k++)']
O['PP']=['const HV& p = s->s[k];','const HV& p = s->gi(k);','const HV& p = ((const HV*)(s + 1))[k];','const HV& p = *(s->s + k);','const HV (&ar)[8] = s->s; const HV& p = ar[k];','const HV& p = ((const HV*)((const char*)s + 32))[k];','const HV& p = *(const HV*)((const char*)s + 32 + k * 16);','const HV* p_ = &s->s[k]; const HV& p = *p_;','const HMu* s_ = static_cast<const HMu*>(a.m_0); const HV& p = s_->s[k];','const HV* p_ = s->gs() + k; const HV& p = *p_;']
O['BO']=['sp3(ms, *a.m_8, p); sh.radius = ((const float*)&p)[3];','sp3(ms, *a.m_8, p); sh.radius = s->rad(k);','sp3(ms, *a.m_8, s->s[k]); sh.radius = ((const float*)&s->s[k])[3];','sp3(ms, *w.m_12->m_8, p); sh.radius = ((const float*)&p)[3];']
O['WE']=['']
SPH=SPH.replace('int gn() const','const HV& gi(int i) const { return s[i]; } float rad(int i) const { return ((const float*)&s[i])[3]; } int gn() const').replace('HV s[8]; };','HV s[8]; };')
if w=='1': solve('00dc2200','_ZN2OaC1ERK2CbS2_RK2InPv',G+t+SPH+B,**O)

if w=='2':
  t=t.replace('virtual ~Oa(); };','virtual ~Oa(); void* operator new(__SIZE_TYPE__ n) { Oa* b = (Oa*)TM->al(n, 32); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->de(p, 56, 32); } };')
  O['CR']=['return new Oa(a, b, i, m);','Oa* r = new Oa(a, b, i, m); return r;']
  solve('00dc13fc','_Z2crRK2CbS1_RK2InPv',G+t+SPH+'inline '+B+' Ag* cr(const Cb& a, const Cb& b, const In& i, void* m) { <CR> }',**O)

if w=='3':
  G=G; OBC=1
  t=t.replace('virtual ~Oa(); };','virtual ~Oa(); void* operator new(__SIZE_TYPE__ n) { Oa* b = (Oa*)TM->al(n, 32); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->de(p, 56, 32); } };')
  DD=' struct Ob : Oa { Ob(const Cb& a, const Cb& b, const In& i, void* m) : Oa(<AB>, i, m) {} virtual ~Ob(); }; struct Oc : Ob { Oc(const Cb& a, const Cb& b, const In& i, void* m) : Ob(<AC>, i, m) {} virtual ~Oc(); };'
  O['AB']=['b, a','a, b']; O['AC']=['a, b','b, a']
  O['PP']=O['PP'][5:7]; O['LP']=O['LP'][:1]; O['BO']=O['BO'][:1]
  O['CR']=['return new Oc(a, b, i, m);']
  solve('00dc48c8','_Z2crRK2CbS1_RK2InPv',G+t+SPH+'inline '+B+DD+' Ag* cr(const Cb& a, const Cb& b, const In& i, void* m) { <CR> }',**O)
