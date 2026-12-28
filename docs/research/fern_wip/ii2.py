from ih3 import *
b=open(S+'/hp/ih9.cpp').read(); init('00d191a0',b)
i=b.index('W::~W()') ; j=b.index('// as ._ZN1WD1Ev'); k=b.rfind('static inline',0,i); print(b[k:j])
fr_=re.search(r'void fr\(El& e\) \{.*?\n',b).group(0)
AI='static inline __attribute__((always_inline)) '
h0='void* const p = e.p; Ca c(p, g_cls);'
FR=[fr_.replace(h0,x) for x in ('Ca c(e.p, g_cls); void* const p = e.p;','void* p = e.p; Ca c(p, g_cls);','const void* const p = e.p; const Ca c(p, g_cls);','Ca c(e.p, g_cls);','const Ca& c = Ca(e.p, g_cls); void* const p = e.p;')]
FR=[x if 'p = e.p' in x else x.replace('TM->fst(p); }','TM->fst(e.p); }') for x in FR]
sp=fr_.replace('void fr(El& e) { void* const p = e.p;','void fr_(void* const p, Pm& m_) {').replace('e.m)','m_)').replace('= e.m;','= m_;')
FR+=[sp+AI+'void fr(El& e) { fr_(e.p, e.m); }\n',sp.replace('void* const p','void* p')+AI+'void fr(El& e) { fr_(e.p, e.m); }\n']
FR+=[fr_.replace(h0,'void* const p = e.p; const char* const cl = g_cls; Ca c(p, cl);')]
fq=re.search(r'void fe\(const En& e\) \{.*?\n',b).group(0)
lp=b[k:j]
LP=[AI+'void lp(Ar<El>& a) { %s }\nW::~W() { lp(m_0); }\n'%x for x in ('for (int i = 0; i < a.n; i++) { El& e = a[i]; fr(e); a[i].m.~Pm(); }','for (int i = 0; i < a.n; ++i) { fr(a[i]); (&a[i])->m.~Pm(); }','const int z = 0; for (int i = z; i < a.n; i++) { fr(a.d[i]); a.d[i].m.~Pm(); }','int i = 0; while (i < a.n) { fr(a[i]); a[i].m.~Pm(); i++; }')]
LP+=['W::~W() { Ar<El>& a = m_0; for (int i = 0; i < a.n; i++) { fr(a[i]); a[i].m.~Pm(); } }\n',AI+'void dl(El* d, int n) { }\n'+lp]
fo='for (int i = 0; i < n; i++) { const Mb& m = d[i];'
assert fo in b
s=cds('00d191a0',b,[('fr',fr_,FR),('lp',lp,LP)],secs=60,out='hp/ii2'); raw(s,n=0,m=60)
