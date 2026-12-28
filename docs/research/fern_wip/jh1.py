from hv1 import *; import gmk
s=open(S+'/qout/hk3_00d11bc0.cpp').read(); s=s[:s.index('// as')].replace('stub_','').replace('stub_lcp','lcp')
i=s.index('struct Ob;')
t=s[:i]+'''
struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm(); }; struct Sm { void* d; int n; int h; u32 q; Sm(long t) __asm__("fn_01056a94"); ~Sm(); };
struct Ch { void* p; int n; u32 c; }; struct E8 { u32 a, b; };
struct Tr : RO { virtual void t0(); virtual RO* cl(); }; extern Tr* gTr;
template <class T> struct Rp { T* p; Rp() : p(0) {} void operator=(T* o) { if (o) o->addr(); if (p) p->remr(); p = o; } };
struct W0 : RO { virtual ~W0(); virtual void w0(); }; struct W : W0 { int m_8; void* m_12; Pm m_16; Sm m_28; Rp<RO> m_44; int m_48; Ar<void*> m_52; Ar<Ch> m_64; Ar<E8> m_76; Ar<u32> m_88; W(); virtual ~W(); };
W::W() : m_8(0), m_12(0), m_28(0), m_48(1) { m_44 = gTr->cl(); }
// as ._ZN1WC1Ev 00d11310
'''
print(re.findall(r'struct RO [^\n]*',s)[:1], re.findall(r'void \w*r\(\)[^;]*;',s)[:4])
go('00d11310',t,[],m=60)
