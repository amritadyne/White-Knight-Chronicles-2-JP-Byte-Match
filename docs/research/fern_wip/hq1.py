from gmk import *; import gmk; from hpre import H
import itertools
gmk.FL[:]='-O3 -fno-strict-aliasing -fno-exceptions'.split()
t=H('00c8f588','00c8f930','00c86620','00c86700',27)+'''
template <class T, int N> struct Ai : Ar<T> { T st[N]; Ai() : Ar<T>(st, 0, N) {} };
struct Ct { virtual ~Ct(); virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const struct Sh* get(u32 k, void* buf) const; };
struct Sh : RO { int m_8; int m_12; virtual void s4(); virtual const Ct* cont() const; };
struct Cb { const Sh* m_0; u32 m_4; const void* m_8; const Cb* m_12; Cb(const Cb* p) : m_8(p->m_8), m_12(p) {} };
struct Fi { virtual ~Fi(); virtual void s2(); virtual void s3(); virtual void s4(); virtual hkBool en(const struct In& i, const Cb& a, const Cb& b, const Ct& c, u32 k) const; };
struct Ag : RO { void* m_8; Ag(void* m) : m_8(m) {} virtual ~Ag() {} virtual void a4(); };
struct Ds { typedef Ag* (*CF)(const Cb& a, const Cb& b, const In& i, void* m); struct R { CF f; int x[4]; }; char p[416]; u8 t0[32][32]; u8 t1[32][32]; R r[64]; 
  int ix(int a, int b, int s) const { return s ? t1[a][b] : t0[a][b]; } CF cf(int a, int b, int s) const { return r[ix(a, b, s)].f; } };
struct In { Ds* m_0; char p[44]; const Fi* m_48; char q[28]; int m_80; };
struct Pr { u32 m_0; Ag* m_4; };
struct Oa : Ag { Ai<Pr, 4> m_12; Oa(const Cb& a, const Cb& b, const In& i, void* m); virtual ~Oa(); };
Oa::Oa(const Cb& a, const Cb& b, const In& i, void* m) : Ag(m) {
  Cb w(&a); const Ct* c = a.m_0->cont(); m_12.rv(c->num());
  for (u32 k = c->first(); k != (u32)-1; k = c->next(k)) {
    char buf[256] __attribute__((aligned(16)));
    w.m_0 = c->get(k, buf); w.m_4 = k;
    if (i.m_48->en(i, b, a, *c, k)) {
      Pr& e = m_12.eu(); Ag* g = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_0 = k; e.m_4 = g;
    }
  }
}
// as ._ZN2OaC1ERK2CbS2_RK2InPv 00db4e78
'''
t=t.replace('int cap() const','Ar(T* p, int m, int k) : d(p), n(m), c(0x80000000 | k) {} T& eu() { return d[n++]; } T& eu2() { T& r = d[n]; n++; return r; } int cap() const')
if __name__=='__main__':
  init('00db4e78',t); ev([(t,'0'),(rp(('m_12.eu()','m_12.eu2()'))(t),'eu2')],out='hp/hq'); show(t,w=200); raw(t,n=0,m=110)
