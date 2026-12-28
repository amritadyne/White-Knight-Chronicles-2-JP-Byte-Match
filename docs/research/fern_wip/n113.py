import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
s=open('src/game/hkReferencedObject_5_getmember.cpp').read(); H=s[:s.index('const hkClassMember* fn_00c92b10')]; J=[]
N1=['int n = 0; for (const hkClass* p = a0; p; p = p->m_parent) n += p->m_numDeclaredMembers;','int n = a0->m_numDeclaredMembers; for (const hkClass* p = a0->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers;','int n = a0->m_numDeclaredMembers; const hkClass* p = a0->m_parent; while (p) { n += p->m_numDeclaredMembers; p = p->m_parent; }','int n = nm(a0);','int n = nm2(a0);']
L=['int local = a1 - n; const hkClass* c = a0; do { local += c->m_numDeclaredMembers; if (local >= 0) { return &c->m_declaredMembers[local]; } c = c->m_parent; } while (c); return &a0->m_declaredMembers[0];',
'int local = a1 - n; const hkClass* c = a0; for (;;) { local += c->m_numDeclaredMembers; if (local >= 0) break; c = c->m_parent; if (!c) return a0->m_declaredMembers; } return &c->m_declaredMembers[local];',
'int local = a1 - n + a0->m_numDeclaredMembers; const hkClass* c = a0; while (local < 0) { c = c->m_parent; if (!c) return a0->m_declaredMembers; local += c->m_numDeclaredMembers; } return &c->m_declaredMembers[local];',
'int local = a1 - n; for (const hkClass* c = a0; c; c = c->m_parent) { local += c->m_numDeclaredMembers; if (local >= 0) return &c->m_declaredMembers[local]; } return a0->m_declaredMembers;',
'int local = a1 - n; const hkClass* c = a0; do { local += c->m_numDeclaredMembers; if (local >= 0) { return c->m_declaredMembers + local; } c = c->m_parent; } while (c != 0); return a0->m_declaredMembers;']
hp='static inline int nm(const hkClass* c) { int n = c->m_numDeclaredMembers; for (const hkClass* p = c->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; return n; } static inline int nm2(const hkClass* c) { int n = 0; while (c) { n += c->m_numDeclaredMembers; c = c->m_parent; } return n; }\n'
for a in N1:
  for b in L:
    for h in (0,1,2):
      b2=b if h==0 else b.replace('const hkClass* c = a0;','u32 c0 = (u32)a0; const hkClass* c = (const hkClass*)c0;') if h==1 else b.replace('a1 - n','(a1 - n)')
      J.append((H+hp+'const hkClassMember* fn_00c93590(const hkClass* a0, int a1) { %s %s }\n}\n'%(a,b2),(N1.index(a),L.index(b),h)))
      # as members
R=run('00c93590','fn_00c93590',J,HF,4); keep('00c93590','fn_00c93590','hk3',R,J)
# e512d0
x=open(S+'/x9_00e512d0.cpp').read(); J=[]
A=x[x.rindex('{ En_00e512d0* a'):]
for a in ('En_00e512d0* a = m_16;','u32 h = (u32)m_16; En_00e512d0* a = (En_00e512d0*)h;','u32 h = m_16u; En_00e512d0* a = (En_00e512d0*)h;'):
  for b in ('En_00e512d0* b = m_20;','En_00e512d0* const b = m_20;','En_00e512d0* b0 = m_20; En_00e512d0* b = b0;'):
    for e in ('Ev_00e512d0 e(0xffff, P, a, b, this, Q);','Ev_00e512d0 e(0xffff, P, m_16, m_20, this, Q);'):
      for c in ('fn_00e3a318(a->w, e);','fn_00e3a318(m_16->w, e);','fn_00e3a318(gw(a), e);','fn_00e3a318(gw(m_16), e);','Wd_00e512d0& w = *a->w; fn_00e3a318(&w, e);'):
        for f in ('fi(a, e); fi(b, e);','fi(m_16, e); fi(m_20, e);','fi2(*a, e); fi2(*b, e);'):
          for pq in (('p','q'),('q','p')):
            t='{ '+a+' '+b+' '+e.replace('P',pq[0]).replace('Q)',pq[1]+')')+' '+c+' '+f+' }\n'
            y=x.replace(A,t).replace('En_00e512d0* m_16;','union { En_00e512d0* m_16; u32 m_16u; };').replace('\nstruct CM_','\nstatic inline Wd_00e512d0* gw(En_00e512d0* a) { return a->w; } static inline void fi2(En_00e512d0& a, const Ev_00e512d0& e) { if (a.m_516) a.fc(e); }\nstruct CM_',1)
            J.append((y,t))
sy='_ZN11CM_00e512d01rEPvS0_'; R=run('00e512d0',sy,J,HF,2); keep('00e512d0',sy,'hk3',R,J)
x=open(S+'/x9_00dccf04.cpp').read(); J=[]
A=x[x.rindex('{ const Sh_'):]; print(A)
for sd in ('const Sh_00dccf04* s = a.m_0;','const Sh_00dccf04& s = *a.m_0;','const Sh_00dccf04* const s = a.m_0;'):
  for g in ('if (m_16) { TWO m_16->p(c, b, i, o); }','Ag_00dccf04* g = m_16; if (g) { TWO g->p(c, b, i, o); }','if (Ag_00dccf04* g = m_16) { TWO g->p(c, b, i, o); }','if (m_16) { TWO ds(m_16, c, b, i, o); }','if (m_16) { Ag_00dccf04& g = *m_16; TWO g.p(c, b, i, o); }','if (m_16) { Ag_00dccf04* g = m_16; TWO g->p(c, b, i, o); }','if (m_16 != 0) { TWO at1()->p(c, b, i, o); }'):
    for ini in ('Cd_00dccf04 c; c.m_8 = a.m_8; c.m_12 = &a;','Cd_00dccf04 c; c.m_12 = &a; c.m_8 = a.m_8;'):
      for o1 in ('c.m_0 = s->m_16; c.m_4 = (u32)-1;','c.m_4 = (u32)-1; c.m_0 = s->m_16;'):
        for two in ('c.m_0 = s->m_24; c.m_4 = 0;','c.m_4 = 0; c.m_0 = s->m_24;'):
          for od in (0,1):
            b=sd+' '+ini+' '+o1+' m_12->p(c, b, i, o); '+g.replace('TWO',two)
            if od: b=ini+' '+sd+' '+o1+' m_12->p(c, b, i, o); '+g.replace('TWO',two)
            if 'Sh_00dccf04& s' in sd: b=b.replace('s->','s.')
            y=x.replace(A,'{ '+b+' }\n').replace('Ag_00dccf04* m_16;','Ag_00dccf04* m_16; Ag_00dccf04* at1() { return m_16; } static void ds(Ag_00dccf04* g, const Cd_00dccf04& a, const Cd_00dccf04& b, const In_00dccf04& i, Ou_00dccf04& o) { g->p(a, b, i, o); }')
            J.append((y,b))
sy='_ZN11BA_00dccf041pERK11Cd_00dccf04S2_RK11In_00dccf04R11Ou_00dccf04'; R=run('00dccf04',sy,J,HF,2); keep('00dccf04',sy,'hk3',R,J)
