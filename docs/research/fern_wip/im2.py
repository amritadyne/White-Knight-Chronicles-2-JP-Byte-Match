from hv1 import *; from cds import *; import itertools
b=open(S+'/hp/fx_00d15d30.cpp').read(); init('00d15d30',b)
i=b.index('struct hkResourceMap {'); j=b.index('hkContainerResourceMap(Rc* c);'); old=b[i:j]
J=[]
for nl in range(0,5):
  for ct in (0,1):
    for sm in range(0,nl+2):
      for tm in (0,1):
       for vd in (0,1):
        s='';p=''
        for k in range(nl+1):
          nm='hkContainerResourceMap' if k==nl else 'L%d_'%k; 
          s+='struct %s%s { '%(nm,(' : '+p) if p else '')+('Sm m_4; ' if sm==k else '')+(('%s() {} '%nm) if ct and k<nl else '')+(('virtual ~%s() {} '%nm) if (vd==0 or k==0) and k<nl or (nl==0) else '')+('virtual void* fo(const char*) const = 0; ' if k==0 and nl else '')
          if k<nl: s+='}; '
          p=nm
        if sm==nl+1: s+='Sm m_4; '
        x=b[:i]+s+b[j:]
        if tm: x=x.replace('hkContainerResourceMap::hkContainerResourceMap(Rc* c) {','hkContainerResourceMap::hkContainerResourceMap(Rc* c) : m_4() {') if sm>=nl else x
        J.append((x,(nl,ct,sm,tm,vd)))
ev(J,out='hp/im2',top=6); raw(open(S+'/hp/im2.cpp').read(),n=1,m=24)
b=open(S+'/hp/fx_00ced9a8.cpp').read(); init('00ced9a8',b)
z='int sz() const { return m_40 - m_36; }'; assert z in b; c='int z = sz();'; assert c in b
Z=[z,'int sz() const { const int a = m_40; return a - m_36; }','int sz() const { return -m_36 + m_40; }','int sz() const { const int e = m_40, s = m_36; return e - s; }','int sz() const { return (int)((const char*)m_40 - (const char*)m_36); }','int sz() const { return szq(this); } static int szq(const Se* p) { return p->m_40 - p->m_36; }','int sz() const { return g40() - g36(); } int g40() const { return m_40; } int g36() const { return m_36; }','int sz() const { union { const Se* a; const Se* b; } u; u.a = this; return u.b->m_40 - u.b->m_36; }','int sz() const { return ((const Sx*)this)->m_40 - ((const Sx*)this)->m_36; }']
CC=[c,'const Se* const me = this; int z = me->sz();','int z = m_40 - m_36;','int z = this->m_40; z -= m_36;','int z; z = sz();','u32 z = sz();','const Se& me = *this; int z = me.m_40 - me.m_36;']
s0='const Se* s_ = this;'; SS=[s0,'','const Se* const s_ = this;']
TT_=['const char* t = ab(b, m_36);','const char* t = b + m_36;','const char* t = ab(b, s_->m_36);']
b=b.replace('struct Se {','struct Sx { u32 z[9]; int m_36, m_40, m_44; }; struct Se {',1)
J=[(b.replace(z,x).replace(c,y).replace(s0,w).replace(TT_[0],v if w or 's_' not in v else TT_[0]),(i,k,l,m)) for i,x in enumerate(Z) for k,y in enumerate(CC) for l,w in enumerate(SS) for m,v in enumerate(TT_)]
ev(J,out='hp/im3',top=6); raw(open(S+'/hp/im3.cpp').read(),n=1,m=24)
