from ih3 import *; from cds import *
b=open(S+'/hp/ii2.cpp').read()
ins='em.ins(q, 0);'; assert ins in b
IQ=re.search(r'void ins_?\([^\n]*?\} ',b[b.index('struct Pm'):]).group(0); print(IQ)
IS=['void ins(const void* k, unsigned long v) __asm__("fn_00cb92e4"); ','void ins_(unsigned long k, unsigned long v) __asm__("fn_00cb92e4"); void ins(const void* k, unsigned long v) { const unsigned long q = (unsigned long)k; ins_(q, v); } ','void ins_(unsigned long k, unsigned long v) __asm__("fn_00cb92e4"); void ins(const void* const& k, unsigned long v) { ins_((unsigned long)k, v); } ','void ins_(long k, long v) __asm__("fn_00cb92e4"); void ins(const void* k, long v) { ins_((long)k, v); } ','void ins(const En* k, u32 v) __asm__("fn_00cb92e4"); ']
g=re.search(r'const int n = a.n; const Mb\* d = a.d; for \(int i = 0; i < n; i\+\+\) \{ const Mb& m = d\[i\];',b).group(0)
G=[g.replace(' const Mb& m = d[i];',x) for x in (' const Mb& m = a.d[i];',' const Mb& m = *(d + i);',' const Mb& m = *(i + d);',' const Mb& m = a[i];')]+[g.replace('const Mb* d = a.d;','const Mb* const d = a.d;'),g.replace('const int n = a.n; const Mb* d = a.d;','const Mb* d = a.d; const int n = a.n;')]
b=b.replace('template <class T> struct Sa { T* d; int n; };','template <class T> struct Sa { T* d; int n; const T& operator[](int i) const { return d[i]; } };')
C=re.search(r'q && em.has\(q\) && em.get\(q, 0\)',b).group(0)
s=cds('00d191a0',b,[('ins',IQ,IS),('c',ins,['em.ins(m.e, 0);','{ Pm& f = em; f.ins(q, 0); }','em.ins((const void*)(unsigned long)q, 0);','e.m.ins(q, 0);','(&em)->ins(q, 0);']),('g',g,G),('ca','struct Ca { const void* a; const void* b;',['struct Ca { const void* a; const void* b; int c;','struct Ca { const void* a; const void* b; int c, d;']),('en','const Sa<En>& a = (const Sa<En>&)',['const Sa<En> a = (const Sa<En>&)'])],secs=70,out='hp/ii4'); raw(s,n=0,m=60)
