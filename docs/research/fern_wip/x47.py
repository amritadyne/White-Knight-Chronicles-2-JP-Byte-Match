from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00e64ac0').read()
R('00e64ac0',[('switch (x->ty())',['switch ((int)x->ty())','const int y = x->ty(); switch (y)','const At::T y = x->ty(); switch (y)','switch (x->m_0_)','switch ((short)x->m_0_)']),('X = -1',['X = -100','X = -1, Z = 10000'])])
for a in ('00e6ec00','00e6e720'):
    s=open(K%a).read()
    ra=re.search(r'static inline void ra\(.*?\) \{ .*? a\.n = 0; \}',s).group(0); print(ra)
    lp='const int k = a.n; for (int i = 0; i < k; i++) if (a[i]) fn_00c922e8(a[i]); '
    aq=re.search(r'template <class T> struct Aq \{.*?\};',s).group(0)
    A=['static inline void ra(const Aq<B*>& a_) { Aq<B*>& a = (Aq<B*>&)a_; '+lp+'a.n = 0; }',
       'static inline void ra(Aq<B*>& a) { '+lp+'a.cl(); }','static inline void ra(Aq<B*>& a) { '+lp+'cl(&a); }',
       'static inline void ra(Aq<B*>* a_) { Aq<B*>& a = *a_; '+lp+'a.n = 0; }','static inline void rr(B** d, int k) { for (int i = 0; i < k; i++) if (d[i]) fn_00c922e8(d[i]); } static inline void ra(Aq<B*>& a) { rr(a.d, a.n); a.n = 0; }',
       'static inline void ra(Aq<B*>& a) { const Aq<B*>& c = a; const int k = c.n; for (int i = 0; i < k; i++) if (c.d[i]) fn_00c922e8(c.d[i]); a.n = 0; }']
    q=aq.replace('int n; int c;','int n; int c; void cl() { n = 0; }')+' static inline void cl(Aq<B*>* a) { a->n = 0; }'
    R(a,[(ra,A),(aq,[q,q.replace('~Aq() { if (c >= 0) TM','~Aq() { if ((c & 0x80000000) == 0) TM'),q.replace('~Aq() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }','void re() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } ~Aq() { re(); }')]),
     (re.search(r'T::~T\(\) \{.*?\}',s).group(0),['T::~T() { T& t = *this; ra(t.m_8); ra(t.m_44); ra(t.m_20); ra(t.m_32); }','static inline void al(const T* u) { T* t = (T*)u; ra(t->m_8); ra(t->m_44); ra(t->m_20); ra(t->m_32); }\nT::~T() { al(this); }','static inline void al(T* t) { ra(t->m_8); ra(t->m_44); ra(t->m_20); ra(t->m_32); }\nT::~T() { al(this); }'])])
