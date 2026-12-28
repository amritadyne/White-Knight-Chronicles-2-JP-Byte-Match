from hv1 import *; import gmk
s=open(S+'/hp/ipa.cpp').read().replace('// as ._ZN1TD1Ev 00f38c28','// as ._ZN1TD2Ev 00f39048'); init('00f39048',s); raw(s,n=1,m=30)
r0=re.search(r'static inline int rw\(int n\) \{[^}]*\}',s).group(0)
X=['void ad(void* p) { n++; *(void**)p = h; h = p; }','m_28[r].n >= m_24','if (m_28[r].n']
i=s.index('void fr(int r'); print(s[i:s.index('\n',i)]); print(s[s.index('struct T {'):][:700])
