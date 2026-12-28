from hv1 import *; from cds import cds; from oclimb import *; import itertools
w=sys.argv[1]
if w=='a':
  s=open(S+'/hp/ka1.cpp').read(); init('00e01db4',s); i=s.index('b[15] = 0;'); e=s.index('}\n// as')
  s=s.replace('extern const hkV c1, c2;','extern const hkV c1; extern hkV c2;')
  J=[(s,'0')]
  for n,(o,x) in enumerate([('hkV u;','hkV u_[3]; hkV& u = u_[2];'),('hkV u;','struct { V4 a[2]; hkV u; } z; hkV& u = z.u;'),('hkV u;','hkV u; hkV u1; hkV u2; u1.q = u1.q; u2.q = u2.q;'),('u.q = vec_add(v.q, off.q);','hkV t = v; u.q = vec_add(t.q, off.q);'),('u.q = vec_add(v.q, off.q);','hkV t; t.q = vec_add(v.q, off.q); u = t;')]): 
    assert o in s; J.append((s.replace(o,x),n))
  ev(J,out='hp/ka2a'); s=open(S+'/hp/ka2a.cpp').read(); i=s.index('b[15] = 0;'); e=s.index('}\n// as')
  J=[]
  for p in itertools.permutations(['b[12] = 0;','b[13] = 0;','b[14] = 0;','b[28] = 0;','b[29] = 0;']): J.append((s[:i]+'b[15] = 0; b[30] = 0; '+' '.join(p)+' '+s[e:],' '.join(x[2:4] for x in p)))
  ev(J,out='hp/ka2a',top=3); raw(open(S+'/hp/ka2a.cpp').read(),n=0,m=40)
if w=='c':
  s=open(S+'/hp/jz2c.cpp').read(); init('00fd20d4',s); g='m_16.get(l.t[i].m)'
  J=[(s,'0')]
  for a in ['m_16.s & l.t[i].m','(u16)(m_16.s & l.t[i].m)','l.t[i].m & m_16.s','gt(l.t[i].m)','m_16.get(l.t[i].m)']:
    for b in ['m_16.clr(l.t[i].m)','m_16.s &= ~l.t[i].m','cl(l.t[i].m)','{ Fl& f = m_16; f.clr(l.t[i].m); }','{ u16& f = m_16.s; f &= ~l.t[i].m; }','{ u16* f = &m_16.s; *f = *f & ~l.t[i].m; }','m_16.clr(l.t[i].m), 0']:
     for c in ['m_16.or_(1024)','{ u16* f = &m_16.s; *f = *f | 1024; }']:
      J.append((s.replace(g,a).replace('m_16.clr(l.t[i].m)',b).replace('m_16.or_(1024)',c).replace('Fl m_16; void f();','Fl m_16; void f(); bool gt(u16 m) const { return (m_16.s & m) != 0; } void cl(u16 m) { m_16.s &= ~m; }'),(a,b,c)))
  ev(J,out='hp/ka2c',top=5); raw(open(S+'/hp/ka2c.cpp').read(),n=0,m=50)
if w=='e':
  s=open(S+'/hp/jz2e.cpp').read(); t=s.replace('z = g * i->m_48 * f;','z = g * i->m_48;'); 
  r=cds('00fe5938',t,[('x','const float x = g * i->m_16 * f, y = g * i->m_32 * f, z = g * i->m_48;',['const float x = f * (g * i->m_16), y = f * (g * i->m_32), z = g * i->m_48;','const float x = (g * i->m_16) * f; const float y = (g * i->m_32) * f; const float z = g * i->m_48;','const float x0 = g * i->m_16, y0 = g * i->m_32, z = g * i->m_48; const float x = f * x0, y = f * y0;','const float x0 = g * i->m_16, y0 = g * i->m_32, z = g * i->m_48; const float x = x0 * f, y = y0 * f;']),('k','k->m_32[0] = x; k->m_32[1] = y; k->m_32[2] = f;',['k->m_32[2] = f; k->m_32[0] = x; k->m_32[1] = y;']),
   ('j','J* j = *o; const Bd* a = p->m_160; const Bd* b = p->m_176; const V4 n = i->m_0;',['const Bd* a = p->m_160; const Bd* b = p->m_176; const V4 n = i->m_0; J* j = *o;','const V4 n = i->m_0; const Bd* a = p->m_160; const Bd* b = p->m_176; J* j = *o;','const Bd* a = p->m_160; const V4 n = i->m_0; const Bd* b = p->m_176; J* j = *o;']),
   ('f','const float f = i->m_64;',['const float& f = i->m_64;']),('nn','const V4 nn = vec_sub(ZERO(), n);',['V4 nn = ZERO(); nn = vec_sub(nn, n);']),('i','const V4 r1 = rt(b->m_80, nn); j->m_16 = r1;',['j->m_16 = rt(b->m_80, nn); const V4 r1 = j->m_16;'])],secs=50,out='hp/ka2e'); raw(r,n=0,m=60)
if w=='b':
  s=open(S+'/hp/jz2b.cpp').read(); init('00d738a8',s); i=s.index('const V4 p0 = p.q;'); e=s.index(' if (hs(vec_madd(q'); 
  st=[x.strip()+';' for x in s[i:e].split(';') if x.strip()]
  pre=s[:i].replace('pa','pA').replace('pb','pB').replace('pA, pB;','pA, pB;'); post=s[e:]
  st=['const B4 pa = pA;','const B4 pb = pB;']+st
  r=climb(lambda q:pre+' '.join(q)+post,st,80,2,'hp/ka2b'); raw(open(S+'/hp/ka2b.cpp').read(),n=0,m=30)
