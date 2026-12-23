# shared prelude of the 00b2e0b0 class family
from chain import *
PF='''extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
'''
F={}
def ad(xs,sym,*b,**k):
    for x in xs.split(): F.setdefault(x,[]).extend(('%d'%(i+len(F.get(x,[]))),W+(k.get('p') or PF)+t.replace('@@',x)+'\n// as %s %s\n'%(sym.replace('@@',x),x)) for i,t in enumerate(b))
def has(x): return os.path.exists(os.environ["S"]+"/hkok/%s.cpp"%x)
def main():
    import sys
    run({k:v for k,v in F.items() if len(sys.argv)<2 or k in sys.argv[1:]},int(os.environ.get('SHOW','30')))
RI='''void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }'''
RSV=['void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; }',
 'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }',
 'void rs(u32 m) { if (m == n) return; clr(); if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }',
 'void rs(u32 m) { if (m == n) return; clr(); if (m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; p = q; } }',
 'void rs(u32 m) { if (m == n) return; clr(); if (m == 0) return; n = m; p = (T*)fn_00b2e4dc(m * sizeof(T), 16); }',
 'void rs(u32 m) { if (m != n) { clr(); if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } }']
def rsv(x):
    F[x]+=[(l+'r%d'%k,s.replace(RI,r)) for l,s in list(F[x]) for k,r in enumerate(RSV)]
PLN='inline void* operator new(unsigned int, void* p) throw() { return p; }\n'
AVG='void rsv(u32 m) { if (cap > m) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; } '
AVP='bool at(const T& x) { if (n >= cap) return false; new (&d[n]) T(x); n++; return true; } bool push(const T& x) { if (at(x)) return true; rsv(n + 4); return at(x); } '
PA=PLN+PF.replace('T& operator[](int i) { return d[i]; } };\ntemplate <class T> struct Pn',AVG+AVP+'T& operator[](int i) { return d[i]; } };\ntemplate <class T> struct Pn',1)
def nt(ret,name,args,k=''):
    # local function that may throw, so its caller keeps the cleanup
    ps=[x.strip() for x in args.split(',')]; v='abcdefgh'
    return 'extern "C" { static __attribute__((noinline)) %s %s(%s) { __asm__ volatile ("" : : %s : "memory"); stub_any();%s } }\n'%(ret,name,', '.join('%s %s'%(p,v[i]) for i,p in enumerate(ps)),', '.join('"r"(%s)'%v[i] for i in range(len(ps))),'' if ret=='void' else ' return 0;')
PL2='extern "C" void fn_00bcc290(void*, void*);\ninline void* operator new(unsigned int, void* p) throw() { return p; }\ninline void operator delete(void* a, void* b) { fn_00bcc290(a, b); }\n'
OPD=PF.replace('T& operator[](int i) { return d[i]; } };\ntemplate <class T> struct Pn',AVG+AVP+'''void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); n = 0; d = 0; cap = 0; } } Ar& operator=(const Ar& o); T& operator[](int i) { return d[i]; } };
template <class T> struct Pn''',1)
