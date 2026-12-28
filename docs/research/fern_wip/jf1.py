from hv1 import *; import gmk,itertools
hd=open(S+'/hp/jd3.cpp').read(); hd=hd[:hd.index('struct hkV {')]
J=[]
AI={'mem':'struct AI { u16 a; int b; void* m_8; AI(hkFinishLoadedObjectFlag f) { if (f.m_finishing) init(m_8); } void init(void* d) __asm__("fn_00e551d4"); };',
'fl':'struct AI { u16 a; int b; void* m_8; AI(hkFinishLoadedObjectFlag f) { fin(f); } void fin(hkFinishLoadedObjectFlag f) { if (f.m_finishing) init(m_8); } void init(void* d) __asm__("fn_00e551d4"); };',
'ro':'struct AI { u16 a; int b; void* m_8; AI(hkFinishLoadedObjectFlag f) { if (f.m_finishing) init(this->m_8); } void init(void* d) __asm__("fn_00e551d4"); };',
'n':'struct AI { u16 a; int b; void* m_8; AI() {} AI(hkFinishLoadedObjectFlag f) {} void fin() { init(m_8); } void init(void* d) __asm__("fn_00e551d4"); };'}
SS='struct SS { SS(hkFinishLoadedObjectFlag f) __asm__("fn_00e643c8"); u32 z[4]; };'
CB={'1':'struct CB : hkReferencedObject { u32 m_8; CB(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {} virtual ~CB(); };','2':'struct C0 : hkReferencedObject { u32 m_8; C0(hkFinishLoadedObjectFlag f) : hkReferencedObject(f) {} virtual ~C0(); }; struct CB : C0 { CB(hkFinishLoadedObjectFlag f) : C0(f) {} virtual ~CB(); };'}
IN={'plain':'%s','sav':'%s'}
BD={'a':': CB(f), m_12(f), m_24(f) { if (f.m_finishing) m_12.init(this); }','b':': CB(f), m_12(f), m_24(f) { if (f.m_finishing) { hkReferencedObject* t = this; m_12.init(t); } }','c':': CB(f), m_12(f), m_24(f) { AI* const p = &m_12; if (f.m_finishing) p->init(this); }','d':': CB(f), m_12(f), m_24(f) { if (f.m_finishing) { new (&m_12) AI(); m_12.init(this); } }','e':': CB(f), m_12(f), m_24(f) { if (f.m_finishing != 0) { ((AI*)&m_12)->init((CB*)this); } }','h':': CB(f), m_12(f), m_24(f) { if (!f.m_finishing) return; m_12.init(this); }','i':': CB(f), m_12(f), m_24(f) { fin(f); } void GD::fin(hkFinishLoadedObjectFlag f) { if (f.m_finishing) m_12.init(this); }'}
for (i,a),(c,b),(k,v) in itertools.product(AI.items(),CB.items(),BD.items()):
  if k=='i': continue
  J.append((hd+a+'\n'+SS+'\n'+b+'\nstruct GD : CB { AI m_12; SS m_24; GD(hkFinishLoadedObjectFlag f); virtual ~GD(); };\nGD::GD(hkFinishLoadedObjectFlag f) '+v+'\n// as ._ZN2GDC1E24hkFinishLoadedObjectFlag 00e61da4\n',(i,c,k)))
init('00e61da4',J[0][0])
for fl in ('-O2','-O3'):
  gmk.FL[:]=[fl,'-fno-strict-aliasing','-fno-exceptions']; ev(J,out='hp/jf1'+fl,top=4); raw(open(S+'/hp/jf1%s.cpp'%fl).read(),n=0,m=50)
