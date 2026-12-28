from hv1 import *; import gmk,itertools
hd=open(S+'/hp/jd3.cpp').read(); hd=hd[:hd.index('struct hkV {')]
def mk(ar,body,inl,ini,ai):
  A=''.join('struct A%d { %s; int n; int c; %s };'%(i,'void* d',ar.replace('AR','A%d'%i)) for i in range(4))
  T=ini
  return hd+'extern "C" void fn_00e551d4(void* a, void* t);\n'+A+'''
struct AI { u16 m_4; %s };
struct SI { u32 a; int b; u32 c, d; %s };
struct SC { SI i; A%d m_16; A%d m_28; A%d m_40; A%d m_52; SC() { } };
struct CB : hkReferencedObject { u32 m_8; CB() : m_8(0) {} virtual ~CB() {} virtual void c0(); };
struct GD : CB { AI m_12; SC m_24; GD(); virtual ~GD(); virtual void c0(); };
GD::GD() %s
// as ._ZN2GDC1Ev 00e61cb4
'''%(ai,inl,*T,body)
if __name__=='__main__':
  J=[]
  AR=['AR() : d(0), n(0), c(0x80000000) {}','AR() { c = 0x80000000; d = 0; n = 0; }','AR() { d = 0; n = 0; c = 0x80000000; }']
  AI={'ctor':'u32 z; u32 w; AI() : m_4(1) {} void in(void* t) { fn_00e551d4(this, t); }','ro':'u32 z, w; AI() : m_4(1) {} void in(void* t) { fn_00e551d4(this, t); }'}
  SI=['SI() { b = 16; d = 0; a = 0; c = 0; }','SI() : a(0), b(16), c(0), d(0) {}','SI() : a(0), b(16), c(0), d(0) { }','SI() { cl(); } void cl() { b = 16; d = 0; a = 0; c = 0; }','SI() { d = 0; b = 16; c = 0; a = 0; }']
  for (i,a),(j,s),p,(k,v) in itertools.product(enumerate(AR),enumerate(SI),((0,1,2,3),(0,0,0,0),(0,1,0,1),(0,0,1,1),(0,1,1,1),(0,0,0,1),(0,1,2,2),(0,0,1,2)),AI.items()):
    J.append((mk(a,'{ m_12.in(this); }',s,p,v),(i,j,p,k)))
  init('00e61cb4',J[0][0]); ev(J,out='hp/je1',top=6); raw(open(S+'/hp/je1.cpp').read(),n=0,m=70)
