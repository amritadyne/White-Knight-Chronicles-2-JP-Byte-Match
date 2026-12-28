from ip2 import *
G='struct TN { u32 p[9]; int m_24; Rw m_28[40]; void put(int r, void* p, int c) __asm__("fn_00c8e590"); void de(void* p, int n, int cls) __asm__("fn_00c8f930");'; assert G in b
def mk(rw,fr,dl,dt,lp):
  x=b.replace(re.search(r'struct Rw \{.*?\n',b).group(0),['struct Rw { void* h; int n; };\n','struct Fe { Fe* m_n; }; struct Rw { Fe* h; int n; void ad(void* q) { Fe* p = (Fe*)q; n++; p->m_n = h; h = p; } };\n','struct Fe { Fe* m_n; }; struct Rw { Fe* h; int n; bool fl(int m) const { return n >= m; } void ad(void* q) { Fe* p = static_cast<Fe*>(q); const int k = n; Fe* const o = h; n = k + 1; p->m_n = o; h = p; } };\n'][rw])
  A={0:'{ w.n++; *(void**)p = w.h; w.h = p; }',1:'w.ad(p);',2:'w.ad(p);'}[rw]; C='w.fl(m_24)' if rw==2 else 'w.n >= m_24'
  F=['void fr(int r, void* p, int c) { Rw& w = m_28[r]; if (%s) { put(r, p, c); } else %s } };\n'%(C,A),'void fr(int r, void* p, int c) { Rw& w = m_28[r]; const int lim = m_24; if (%s) { this->put(r, p, c); return; } %s } };\n'%(C.replace('m_24','lim'),A),'template <int R> void frt(void* p, int c) { Rw& w = m_28[R]; if (%s) { put(R, p, c); } else %s } void fr(int r, void* p, int c) { if (r == 2) frt<2>(p, c); else frt<11>(p, c); } };\n'%(C,A)][fr]
  x=x.replace(FR,F)
  if dl==1: x=x.replace('void operator delete(void* p) { TT->fr(11, p, 32); }','void operator delete(void* p) { TN& t = gi(); t.fr(11, p, 32); }').replace('void operator delete(void* p) { TT->fr(2, p, 13); }','void operator delete(void* p) { TN& t = gi(); t.fr(2, p, 13); }').replace('#define TM TT','#define TM TT\nstatic inline TN& gi() { return *TT; }')
  if dl==2: x=x.replace('TT->fr(11, p, 32);','dls(p, 32, 32);').replace('TT->fr(2, p, 13);','dls(p, 24, 13);').replace('#define TM TT','#define TM TT\nstatic inline int rw(int n) { return n <= 24 ? 2 : 11; } static inline void dls(void* p, int n, int c) { TT->fr(rw(n), p, c); }')
  bd=['if ((m_0.c & 0x40000000) == 0) { L1 L2 }','if (!(m_0.c & 0x40000000)) { L1 L2 }','if (m_0.lk()) return; L1 L2','if (!m_0.lk()) { c1(); c2(); }'][dt]
  l1=['for (int i = 0; i < m_0.n; i++) delete m_0[i];','for (int i = 0; i < m_0.n; i++) { Ct* const p = m_0[i]; delete p; }','for (int i = 0; i < m_0.size(); i++) { Ct* p = m_0[i]; if (p) delete p; }'][lp]; l2=l1.replace('m_0','m_c').replace('Ct','T')
  bd=bd.replace('L1',l1).replace('L2',l2)
  x=x.replace(D0,'').replace('~T(); void operator','void c1() { %s } void c2() { %s } ~T() { %s } void operator'%(l1,l2,bd)).replace('int cap() const','bool lk() const { return (c & 0x40000000) != 0; } int cap() const',1)
  return x.replace('// as','struct U : T { ~U(); }; U::~U() {} void mk_(void* p) { ((T*)p)->~T(); }\n// as')
if __name__=='__main__':
  J=[(mk(*k),k) for k in itertools.product((0,1,2),(0,1,2),(0,1,2),(0,1,2,3),(0,1,2))]
  R=[]
  def f(j):
    r=[]
    for y in ('_ZN1TD1Ev',):
      try: O=comp(y,j[0],gmk.FL); r.append((cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),len(O),j[1]))
      except Exception as e: r.append((9999,0,0,j[1]))
    return min(r)
  init('00f38c28',J[0][0])
  with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,J))
  for r in R[:8]: print(r)
  from collections import Counter; print(Counter(r[2] for r in R).most_common(12))
  k=R[0][3]; open(S+'/hp/ip3.cpp','w').write(mk(*k))
