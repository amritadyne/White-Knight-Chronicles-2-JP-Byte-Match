from hv1 import *; import itertools
x=open(S+'/hp/ic1.cpp').read(); init('00df1bf0',x); J=[]
i=x.index('const hkV* fq(const Sq* s) { switch'); j=x.index('// as .'); P=x[:i]; Q=x[j:]
C=[('case 1: case 2: case 6: case 7: case 9: case 14:','&((const So*)%s)->m_80'),('case 0: case 8: case 15:','&((const So*)%s)->m_32'),('case 12:','fq(((const So*)%s)->m_24)'),('case 13:','fq(fch(%s))'),('default:','&g_z')]
f8,f3,f12,f13=[C[k][1] for k in (0,1,2,3)]
def body(o,mode):
  r=''
  for k in o:
    l,e=C[k]; v=e%'s' if '%s' in e else e
    if mode=='ret': r+='%s return %s; '%(l,v)
    if mode=='brk': r+='%s break; '%l if k==4 else '%s return %s; '%(l,v)
    if mode=='var': r+='%s r = %s; break; '%(l,v)
    if mode=='s13': r+='%s s = fch(s); return fq(s); '%l if k==3 else '%s return %s; '%(l,v)
    if mode=='s12': r+='%s { const So* t = (const So*)s; return fq(t->m_24); } '%l if k==2 else '%s return %s; '%(l,v)
    if mode=='s2': r+='%s { const Sq* t = s; %s; } '%(l,'return '+e%'t' if '%s' in e else 'return '+e)
  if mode=='var': return 'const hkV* r; switch (s->ty()) { %s} return r;'%r
  if mode=='brk': return 'switch (s->ty()) { %s} return &g_z;'%r
  return 'switch (s->ty()) { %s}'%r
O=[(0,1,2,3,4),(0,1,3,2,4),(1,0,2,3,4),(3,2,1,0,4),(2,3,0,1,4),(4,0,1,2,3)]
for o in O:
  for m in ('ret','brk','var','s13','s12','s2'):
    b=body(o,m); J.append((P+'const hkV* fq(const Sq* s) { %s }\n'%b+Q,(o,m)))
    J.append((P.replace('const hkV* fq(const Sq* s);','const hkV& fq(const Sq* s);')+'const hkV& fq(const Sq* s) { %s }\n'%b.replace('return &','return ').replace('const hkV* r;','const hkV* r;').replace('return r;','return *r;').replace('r = fq(','r = &fq('),Q and (o,m,'ref')) if 0 else (P+Q,'x')) if 0 else None
    lp='for (;;) { %s }'%b.replace('return fq(((const So*)s)->m_24);','s = ((const So*)s)->m_24; continue;').replace('return fq(fch(s));','s = fch(s); continue;'); J.append((P+'const hkV* fq(const Sq* s) { %s }\n'%lp+Q,(o,m,'loop')))
    l2='for (;;) { %s }'%b.replace('return fq(((const So*)s)->m_24);','s = ((const So*)s)->m_24; continue;'); J.append((P+'const hkV* fq(const Sq* s) { %s }\n'%l2+Q,(o,m,'loop12')))
    J.append((P+'static inline const hkV* fr(const Sq* s) { %s }\nconst hkV* fq(const Sq* s) { return fr(s); }\n'%b+Q,(o,m,'wr')))
    J.append((P+'const hkV* fq(const Sq* s) { %s }\n'%b.replace('fq(fch(s))','fr(fch(s))').replace('fq(((','fr(((')+Q,(o,m,'wr2')) if 0 else (P.replace('const hkV* fq(const Sq* s);','const hkV* fq(const Sq* s); static const hkV* fr(const Sq* s);')+'static const hkV* fr(const Sq* s) { %s }\nconst hkV* fq(const Sq* s) { return fr(s); }\n'%b.replace('fq(','fr(')+Q,(o,m,'st')))
# class method
for o in O:
    b=body(o,'ret').replace('((const So*)s)','((const So*)this)').replace('s->ty()','ty()').replace('fq(fch(s))','fch(this)->fq()').replace('fq(((const So*)this)->m_24)','((const So*)this)->m_24->fq()')
    y=P.replace('virtual int ty() const;','virtual int ty() const; const hkV* fq() const;').replace('const hkV* fq(const Sq* s);','')+'const hkV* Sq::fq() const { %s }\n'%b+'// as ._ZNK2Sq2fqEv 00df1bf0\n'; J.append((y,(o,'meth')))
ev(J,out='hp/ic3',top=6)
