from hv1 import *; import gmk,itertools
hd=open(S+'/hp/je_s.cpp').read(); hd=hd[:hd.index('struct A : hk')]
AV=['AR() : d(0), n(0), c(0x80000000) {}','AR() { c = 0x80000000; d = 0; n = 0; }']
def mk(ar,si,p,lay,lv):
  A=''.join('struct Y%d { void* d; int n; int c; %s }; '%(i,ar.replace('AR','Y%d'%i)) for i in range(4))
  dec=' '.join('Y%d m_%d;'%(x,40+12*i) for i,x in enumerate(p))
  sidef='struct SI { u32 a; int b; u32 c, d; %s }; '%si
  if lay=='flat': m='SI m_24; '+dec; ex=''
  elif lay=='sc': ex='struct SC { SI i; %s SC() {} }; '%dec; m='SC m_24;'
  elif lay=='sci': ex='struct SC : SI { %s SC() {} }; '%dec; m='SC m_24;'
  elif lay=='body': ex='struct SC { u32 a; int b; u32 c, d; %s SC() { b = 16; d = 0; a = 0; c = 0; } }; '%dec; m='SC m_24;'
  elif lay=='own': ex=''; m='u32 a; int b; u32 c, d; '+dec
  bd='a = 0; b = 16; c = 0; d = 0; ' if lay=='own' else ''
  L={'2':'struct A : hkReferencedObject { int m_8; A() : m_8(0) {} virtual ~A(); }; struct A2 : A { A2() {} virtual ~A2(); };','1':'struct A2 : hkReferencedObject { int m_8; A2() : m_8(0) {} virtual ~A2(); };'}[lv]
  return hd+A+sidef+ex+L+'\nstruct B : A2 { u16 m_12; int m_x16, m_x20; %s B(); virtual ~B(); };\nB::B() : m_12(1) { %s((SO*)&m_12)->init(this); }\n// as ._ZN1BC1Ev 00e61cb4\n'%(m,bd)
if __name__=='__main__':
  SI=['SI() { b = 16; d = 0; a = 0; c = 0; }','SI() : a(0), b(16), c(0), d(0) {}']
  J=[]
  for (i,a),(j,s),p,l,lv in itertools.product(enumerate(AV),enumerate(SI),((0,1,2,3),(0,0,0,0),(0,1,0,1),(0,1,2,2)),('flat','sc','sci','body','own'),'12'):
    J.append((mk(a,s,p,l,lv),(i,j,p,l,lv)))
  init('00e61cb4',J[0][0])
  for fl in ('-O2','-O3'):
    gmk.FL[:]=[fl,'-fno-strict-aliasing','-fno-exceptions']; ev(J,out='hp/je2'+fl,top=4); raw(open(S+'/hp/je2%s.cpp'%fl).read(),n=0,m=50)
