from hv1 import *; from cds import *; import gmk
s=open(S+'/best/00f47328.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00f47328',s); print(gmk.Y)
a='hkArray<int> m_140, m_152;'; assert a in s
i=s.index('VD::VD() {'); e=s.index('}',i)+1; B=s[i:e]; st=[x+';' for x in B[B.index('{')+1:-1].strip()[:-1].split('; ')]
print(st)
mv=[]
for x in range(len(st)):
  for y in range(len(st)):
    if x!=y: q=st[:]; q.insert(y,q.pop(x)); mv.append('VD::VD() { '+' '.join(q)+' }')
mv=list(dict.fromkeys(mv))
C='struct AA { int* d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; '
s=s.replace('struct VD :',C+'struct VD :')
r=cds('00f47328',s,[('ar',a,['hkArray<int> m_140; hkArray<char> m_152;','hkArray<int> m_140; AA m_152;','AA m_140, m_152;']),('u8','u8 m_32; M3','%s'%'hkBool m_32; M3') if 0 else ('ord',B,mv)],secs=100,out='hp/ji1'); raw(r,n=0,m=50)
