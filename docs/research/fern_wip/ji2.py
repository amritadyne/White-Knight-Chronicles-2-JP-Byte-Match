from hv1 import *; from oclimb import *; import gmk
s=open(S+'/hp/ji1.cpp').read(); init('00f47328',s)
i=s.index('VD::VD() {'); e=s.index('}',i)+1; B=s[i:e]
st=['m_16.zero();','m_32 = 0;','m_48.zero();','m_96 = 0;','m_100 = 0;','m_104 = k0;','m_108 = 0;','m_112 = k2;','m_116 = k0;','m_120 = k0;','m_124 = k0;','m_128 = 0;','m_132 = k3;','m_136 = k1;','m_384.zero();','m_400 = 0;']
r=climb(lambda q:s[:i]+'VD::VD() { '+' '.join(q)+' }'+s[e:],st,100,int(sys.argv[1]),'hp/ji2_'+sys.argv[1]); raw(r,n=0,m=30)
