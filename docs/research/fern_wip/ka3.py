from hv1 import *; from cds import cds; from oclimb import *; import itertools
w=sys.argv[1]
if w=='a':
  s=open(S+'/hp/ka2a.cpp').read(); init('00e01db4',s); i=s.index('b[15] = 0;'); e=s.index('}\n// as')
  J=[]
  L=[15,30,12,13,14,28,29]
  for x in itertools.permutations(L):
    if sum(1 for k in range(7) if x.index(L[k])!=k)<=4: J.append((s[:i]+' '.join('b[%d] = 0;'%k for k in x)+' '+s[e:],x))
  J.append((s[:i]+'char* c = (char*)m_64; b[15] = 0; c[14] = 0; b[12] = 0; b[13] = 0; b[14] = 0; c[12] = 0; c[13] = 0; '+s[e:],'c'))
  J.append((s[:i]+'b[15] = 0; b[30] = 0; for (int i = 0; i < 3; i++) b[12 + i] = 0; for (int i = 0; i < 2; i++) b[28 + i] = 0; '+s[e:],'l'))
  J.append((s[:i]+'b[15] = 0; b[30] = 0; b[12] = b[13] = b[14] = 0; b[28] = b[29] = 0; '+s[e:],'m'))
  J.append((s[:i]+'b[15] = 0; b[30] = 0; b[14] = b[13] = b[12] = 0; b[29] = b[28] = 0; '+s[e:],'m2'))
  J.append((s[:i]+'b[30] = b[15] = 0; b[14] = b[13] = b[12] = 0; b[29] = b[28] = 0; '+s[e:],'m3'))
  ev(J,out='hp/ka3a',top=3); raw(open(S+'/hp/ka3a.cpp').read(),n=0,m=40)
if w=='c':
  s=open(S+'/hp/ka2c.cpp').read(); init('00fd20d4',s); i=s.index('m_12 = m_13; m_13 = 0;'); e=s.index(' } if (m_12 == 24')
  O=['m_16.or_(1024);','m_16.s |= 1024;','m_16.or2(1024);','{ Fl& f = m_16; f.s |= 1024; }','{ u16* f = &m_16.s; *f |= 1024; }','{ u16* f = &m_16.s; *f = *f | 1024; }','m_16.or3(1024);']
  J=[]
  for o in O:
    for p in ['m_12 = m_13; m_13 = 0; O','m_12 = m_13; O m_13 = 0;','const u8 z = 0; m_12 = m_13; m_13 = z; O','O m_12 = m_13; m_13 = 0;','const int z = 0; m_12 = m_13; m_13 = z; O','const u8 v = m_13; m_13 = 0; m_12 = v; O','const u8 v = m_13; m_12 = v; m_13 = 0; O','int v = m_13; m_12 = v; m_13 = 0; O','int z = 0; int v = m_13; m_12 = v; m_13 = z; O']:
      J.append((s[:i].replace('struct Fl {','struct Fl { void or2(u16 m) { s |= m; } void or3(int m) { s = (u16)(s | m); }')+p.replace('O',o)+s[e:],(o,p)))
  ev(J,out='hp/ka3c',top=5); raw(open(S+'/hp/ka3c.cpp').read(),n=0,m=50)
