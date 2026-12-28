from hv1 import *; from cds import *; import gmk
s=open(S+'/hp/ipa.cpp').read().replace('// as ._ZN1TD1Ev 00f38c28','// as ._ZN1TD2Ev 00f39048')
r0=re.search(r'static inline int rw\(int n\) \{[^}]*\}',s).group(0)
def RW(k): return 'static inline int rw(int n) { %sif (n <= 24) return 2; return 11; }'%''.join('if (n == %d) return %d; '%(1000+i,20+i) for i in range(k))
i=s.index('void fr(int r'); fr=s[i:s.index('\n',i)]
TB=['{ Rw& w = m_28[r]; w.n++; *(void**)p = w.h; w.h = p; }','{ m_28[r].ad(p); }','{ Rw* const w = &m_28[r]; const int k = w->n; void* const o = w->h; w->n = k + 1; *(void**)p = o; w->h = p; }','{ m_28[r].ad2(p); }']
F=['if (m_28[r].n >= m_24) { put(r, p, c); } else %s','if (m_28[r].n < m_24) %s else { put(r, p, c); }','if (m_24 > m_28[r].n) %s else { put(r, p, c); }','if (m_28[r].n >= m_24) { put(r, p, c); return; } %s']
FR=['void fr(int r, void* p, int c) { %s } };'%(f%t) for f in F for t in TB]
dl='static inline void dls(void* p, int n, int c) { TT->fr(rw(n), p, c); }'; assert dl in s
DLS=['static inline void dls(void* p, int n, int c) { const int r = rw(n); TT->fr(r, p, c); }','static inline void dls(void* p, int n, int c) { TN& t = *TT; t.fr(rw(n), p, c); }','static inline void dls(void* p, int n, int c) { gi().fr(rw(n), p, c); }']
c2='for (int i = 0; i < m_c.size(); i++) { T* p = m_c[i]; if (p) delete p; }'; c1=c2.replace('m_c','m_0').replace('T*','Ct*'); assert c1 in s and c2 in s
v=lambda m,t:['for (int i = 0; i < %s.n; i++) delete %s[i];'%(m,m),'for (int i = 0; i < %s.size(); i++) delete %s[i];'%(m,m),'for (int i = 0; i < %s.n; i++) { %s* const p = %s.d[i]; delete p; }'%(m,t,m),'for (int i = 0; i < %s.size(); i++) { %s* p = %s[i]; p->rm(); }'%(m,t,m),'for (int i = 0; i < %s.size(); i++) { %s* p = %s[i]; if (p) { p->~%s(); %s::operator delete(p); } }'%(m,t,m,t,t)]
s=s.replace('struct Ct { ','struct Ct { ~Ct() {} void rm() { if (this) delete this; } ').replace('struct T { ','struct T { void rm() { if (this) delete this; } ')
r=cds('00f39048',s,[('fr',fr,FR),('dls',dl,DLS),('c1',c1,v('m_0','Ct')),('c2',c2,v('m_c','T')),('rw',r0,[RW(k) for k in (8,14,20,30,36,45)])],secs=100,out='hp/ipc'); raw(r,n=0,m=20)
