from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
for a in ('00e6ec00',):
    s=open(K%a).read()
    ra=re.search(r'static inline void ra\(.*?\) \{ .*? a\.n = 0; \}',s).group(0)
    aq=re.search(r'template <class T> struct Aq \{.*?\};',s).group(0)
    body='const int k = @n; for (int i = 0; i < k; i++) if (@d[i]) fn_00c922e8(@d[i]); '
    D='~Aq() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }'
    A=['template <class T> struct Aq { T* d; int n; int c; '+D+' T& operator[](int i) { return d[i]; } void rr() { '+body.replace('@','')+'n = 0; } };',
     'template <class T> struct Aq { T* d; int n; int c; '+D+' T& operator[](int i) { return d[i]; } void rr() const { '+body.replace('@','')+'((Aq*)this)->n = 0; } };',
     'template <class T> struct Ab { T* d; int n; int c; }; template <class T> struct Aq : Ab<T> { '+D.replace('c >=','this->c >=').replace('(d,','(this->d,').replace('(c &','(this->c &')+' T& operator[](int i) { return this->d[i]; } void rr() { '+body.replace('@','this->')+'this->n = 0; } };',
     'template <class T> struct Aq { T* d; int n; int c; '+D+' T& operator[](int i) { return d[i]; } int sz() const { return n; } void cl() { n = 0; } void rr() { const int k = sz(); for (int i = 0; i < k; i++) { T& p = (*this)[i]; if (p) fn_00c922e8(p); } cl(); } };',
     'template <class T> struct Aq { T* d; int n; int c; void cm() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } ~Aq() { cm(); } T& operator[](int i) { return d[i]; } void rr() { '+body.replace('@','')+'n = 0; } };']
    AS=[ (x,'static inline void ra(Aq<B*>& a) { a.rr(); }') for x in A]
    dt=re.search(r'T::~T\(\) \{.*?\}',s).group(0)
    al='ra(m_8); ra(m_44); ra(m_20); ra(m_32); '
    DT=['static inline void al(const T* u) { T* t = (T*)u; ra(t->m_8); ra(t->m_44); ra(t->m_20); ra(t->m_32); }\nT::~T() { al(this); }',
        'T::~T() { Aq<B*>& a = m_8; ra(a); Aq<B*>& b = m_44; ra(b); Aq<B*>& c = m_20; ra(c); Aq<B*>& d = m_32; ra(d); }',
        'T::~T() { cl(); }','T::~T() { ((const T*)this)->cl(); }',
        'T::~T() { ra(m_8); ra(m_44); ra(m_20); { '+body.replace('@','m_32.')+'m_32.n = 0; } }',
        'T::~T() { '+''.join('{ '+body.replace('@',m+'.')+m+'.n = 0; } ' for m in ('m_8','m_44','m_20','m_32'))+'}',
        'T::~T() { '+''.join('{ '+body.replace('@',m+'.')+'} ' +m+'.n = 0; ' for m in ('m_8','m_44','m_20','m_32'))+'}']
    st='virtual ~T(); };'
    s2=s
    out=[]
    for x,r in AS+[(aq,ra)]:
        for d in [dt]+DT:
            t=s.replace(aq,x).replace(ra,r).replace(dt,d)
            if 'cl(); }' in d: t=t.replace(st,'void cl() const; virtual ~T(); };\ninline void T::cl() const { T* t = (T*)this; '+al.replace('m_','t->m_')+'}' if 'const' in d else 'void cl(); virtual ~T(); };\ninline void T::cl() { '+al+'}')
            out.append(t)
    R(a,[(s,out)])
