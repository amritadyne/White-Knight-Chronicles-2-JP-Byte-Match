from hv1 import *; import itertools; from lcp import pad
b=open(S+'/hp/ip6.cpp').read(); init('00f38c28',b); raw(b,n=2,m=60)
a0=re.search(r'~Ar\(\) \{[^\n]*?\} \}',b).group(0) if re.search(r'~Ar\(\) \{[^\n]*?\} \}',b) else re.search(r'~Ar\(\) \{.*?\}',b).group(0); print(a0)
A=[a0,'~Ar() { if (c >= 0) { TM_& t = *TM; t.de(d, (c & 0x3fffffff) * sizeof(T), 24); } }','~Ar() { if (c >= 0) { const int z = (c & 0x3fffffff) * sizeof(T); TM->de(d, z, 24); } }','~Ar() { rel(); } void rel() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }','~Ar() { if ((c & 0x80000000) == 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }','~Ar() { if (c >= 0) dal(d, (c & 0x3fffffff) * sizeof(T)); }','~Ar() { if (c >= 0) TM->de(d, c * sizeof(T), 24); }','~Ar() { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); }','~Ar() { if (c >= 0) { T* const p = d; TM->de(p, cap() * sizeof(T), 24); } }']
G=[('0','') ,('def','')]
b=b.replace('struct AB {','static inline void dal(void* p, int n) { TM->de(p, n, 24); }\nstruct AB {',1)
J=[(b.replace(a0,x),(i,)) for i,x in enumerate(A)]
J+=[(x.replace('TM_* hkThreadMemory__s_threadMemoryInstance','TN* hkThreadMemory__s_threadMemoryInstance'),n+('same',)) for x,n in []]
U0='struct U : T { ~U(); }; U::~U() {} void mk_(void* p) { ((T*)p)->~T(); }'
for n,u in (('noU','void mk_(void* p) { ((T*)p)->~T(); }'),('U2','struct U { T t; ~U(); }; U::~U() {}'),('one','static inline void q_(); void mk_(T* p) { delete p; }')): J.append((b.replace(U0,u),n))
i=b.index('struct Fe {') ; 
# TN defined before Ar: same type for both TLS declarations
x=b.replace('#undef TM\n',''); k0=x.index('struct Fe {'); k1=x.index('extern __thread TN*'); tn=x[k0:k1]; x=x.replace(tn,''); ln=re.search(r'extern __thread TN\*[^\n]*\n',x).group(0); x=x.replace(ln,'').replace('#define TM TT\n','')
p0=x.index('struct TM_ {'); p1=x.index('\n',x.index('#define TM hk')); x=x[:p0]+tn+ln+'#define TM TT'+x[p1:]
for i,q in enumerate(A): J.append((x.replace(a0,q),('one',i)))
ev(J,out='hp/ip7',top=8)
