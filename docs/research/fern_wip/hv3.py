from hv2 import *
F1=('m_8(0.0f), m_12(-1.0f), m_40(p), m_56(-1.0f) {','m_40(p) { ')
V=[]
for a,b in perms()[:2]:
  for k,x in enumerate(('m_8 = 0.0f; m_12 = -1.0f; m_56 = -1.0f;','m_12 = -1.0f; m_8 = 0.0f; m_56 = -1.0f;','m_56 = -1.0f; m_8 = 0.0f; m_12 = -1.0f;')): V.append((a+str(k),b,(F1[0],F1[1]+x)))
  V.append((a+'u',b,('m_40(p), m_56(-1.0f) {','m_56(-1.0f) { m_40 = p;')))
  V.append((a+'c',b,('m_8(0.0f), m_12(-1.0f), m_40(p), m_56(-1.0f) {','m_40(p) { cl();'),('Sc(P1* p);','void cl() { m_8 = 0.0f; m_12 = -1.0f; m_56 = -1.0f; } Sc(P1* p);')))
  V.append((a+'d',b,('m_8(0.0f), m_12(-1.0f), m_40(p), m_56(-1.0f) {','m_40(p) { cl();'),('Sc(P1* p);','void cl() { m_12 = -1.0f; m_8 = 0.0f; m_56 = -1.0f; } Sc(P1* p);')))
go('00f9a088',t1,V,m=40)
V=[]
hb='Hf(const Hf* p) : m_8(0), m_12(13) { }'
for n,x in (('sh','struct Hf : Sh { int m_16, m_20;'),):
  t2b=t2.replace('struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} };\n','').replace('struct Hf : RO { int m_8; int m_12; int m_16, m_20;','struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} };\nstruct Hf : Sh { int m_16, m_20;').replace(hb,'Hf(const Hf* p) : Sh(13) { }')
V=[('vec'+str(i),*x) for i,x in enumerate([[(' m_80 = p->m_80; m_24 = p->m_24;',' m_24 = p->m_24; m_80 = p->m_80;')],[('m_32 = p->m_32; m_48','m_48'),('m_64 = p->m_64;','m_64 = p->m_64; m_32 = p->m_32;')],[(' m_48 = p->m_48; m_64 = p->m_64; m_80 = p->m_80;',' m_80 = p->m_80; m_48 = p->m_48; m_64 = p->m_64;')],[('m_96[z * m_16 + x]','m_96[x + z * m_16]')]])]
go('00de1b38',t2b,V+perms()[:2],m=60)
t3b=t3.replace('virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual const Sh* get(u32 k, void* buf) const; };\nstatic','virtual u32 next(u32 k) const; virtual const Sh* get(u32 k, void* buf) const; };\nstatic').replace('num() const = 0','num() const').replace('first() const = 0','first() const')
go('00dda438',t3b,[('ext',('0.05f, a','g_tol, a'),('0.05f, b','g_tol, b'),('struct Mo','extern const float g_tol; struct Mo')),('zero',('0.05f, a','0.0f, a'),('0.05f, b','0.0f, b'))],m=50)
