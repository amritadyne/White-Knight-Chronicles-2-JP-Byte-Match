import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
rd=lambda f:open('src/game/%s.cpp'%f).read().split('// as')[0]
def keep(a,sy,pre,R,J):
    x=J[R[0][2]][0]
    if R[0][0]==0: open(S+'/gm/%s_%s.cpp'%(pre,a),'w').write(x.rstrip('\n')+'\n// as .%s %s\n'%(sy,a)); print('  SAVED',a)
    elif R[0][0]<9000: open(S+'/ty/%s_%03d.cpp'%(a,R[0][0]),'w').write('// flags: '+' '.join(HF if pre=='hk3' else ['-O2'])+'\n'+x)
# 1
s=rd('hklock_00f40210').replace('00f40210','00f40450'); J=[]
for d in ('void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((stub_Bs_00f40450*)p)->ms, 20); }',):
  for w in (0,1):
    J.append((s.replace('virtual ~stub_Bs_00f40450(); int z[10]; };','u16 ms, rc; virtual ~stub_Bs_00f40450(); int z[9]; %s };'%d if w==0 else 'virtual ~stub_Bs_00f40450(); u16 ms, rc; int z[9]; %s };'%d),w))
sy='_ZN10T_00f40450D0Ev'; keep('00f40450',sy,'hk3',run('00f40450',sy,J,HF),J)
# 2
s=open('src/game/hkReferencedObject_5_getmember.cpp').read(); H=s[:s.index('const hkClassMember* fn_00c92b10')]
J=[]
for v in range(6):
  sg='const hkClassMember* gm(const hkClass* a0, int a1)'
  body=['int n = 0; for (const hkClass* p = a0->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; int i = a1 - n; if (i >= 0) return a0->m_declaredMembers + i; return fn_00c92b10_(a0->m_parent, a1);',
   'int n = a0->m_numDeclaredMembers; for (const hkClass* p = a0->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; int local = a1 - n; const hkClass* c = a0; while (c) { local += c->m_numDeclaredMembers; if (local >= 0) { return &c->m_declaredMembers[local]; } c = c->m_parent; } return &a0->m_declaredMembers[0];',
   'int n = a0->m_numDeclaredMembers; for (const hkClass* p = a0->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; int local = a1 - n; for (const hkClass* c = a0; c; c = c->m_parent) { local += c->m_numDeclaredMembers; if (local >= 0) return &c->m_declaredMembers[local]; } return &a0->m_declaredMembers[0];',
   'int n = nm(a0); int local = a1 - n; const hkClass* c = a0; while (c) { local += c->m_numDeclaredMembers; if (local >= 0) { return &c->m_declaredMembers[local]; } c = c->m_parent; } return &a0->m_declaredMembers[0];',
   'int n = nm(a0); int local = a1 - n; const hkClass* c = a0; do { local += c->m_numDeclaredMembers; if (local >= 0) { return &c->m_declaredMembers[local]; } c = c->m_parent; } while (c); return &a0->m_declaredMembers[0];',
   'int n = nm(a0); int local = a1 - n; const hkClass* c = a0; while (c) { local += c->m_numDeclaredMembers; if (local >= 0) break; c = c->m_parent; } return c ? &c->m_declaredMembers[local] : a0->m_declaredMembers;'][v]
  for t in ('T3','hkClassMember'):
    for nn in ('static inline int nm(const hkClass* c) { int n = c->m_numDeclaredMembers; for (const hkClass* p = c->m_parent; p; p = p->m_parent) n += p->m_numDeclaredMembers; return n; }','static inline int nm(const hkClass* c) { int n = 0; while (c) { n += c->m_numDeclaredMembers; c = c->m_parent; } return n; }'):
      h=H+'const hkClassMember* fn_00c92b10_(const hkClass*, int);\n'+nn+'\n'
      J.append((h+sg.replace(' gm(',' fn_00c93590(')+' { '+body+' }\n}\n',(v,nn[-60:-40])))
keep('00c93590','fn_00c93590','hk3',run('00c93590','fn_00c93590',J,HF),J)
# 3
s=rd('sg_00a2ddb0').replace('00a2ddb0','00a2dd4c'); J=[]
for e in ('b->m_0[d / 32] |= 1 << (d & 31);','b->m_0[d / 32] |= (1 << (d & 31));','b->m_0[d / 32] = b->m_0[d / 32] | (1 << (d & 31));','b->m_0[d / 32] |= 1u << (d & 31);','u32 m = 1 << (d & 31); b->m_0[d / 32] |= m;','b->m_0[d / 32] |= 1 << (d % 32);','b->m_0[d >> 5] |= 1 << (d & 31);','int k = d & 31; b->m_0[d / 32] |= 1 << k;'):
  J.append((s.replace('b->m_0[d / 32] &= ~(1 << (d & 31));',e),e))
sy='_Z10f_00a2dd4cP11Bm_00a2dd4ci'; keep('00a2dd4c',sy,'u2',run('00a2dd4c',sy,J,['-O2']),J)
# 4
s=rd('hk3_00ca5674').replace('00ca5674','00ca57b4'); sy='_ZN12PS3_00ca57b4D0Ev'; J=[(s,0),(s.replace('27);','22);'),1),(s.replace(', 27)',', 22)'),2)]
keep('00ca57b4',sy,'hk3',run('00ca57b4',sy,J,HF),J)
# 5
s=rd('hk3_00e53680').replace('00e53680','00e512d0'); J=[]
i=s.index('struct CM_00e512d0 {') if 'struct CM_00e512d0 {' in s else 0
H=s[:s.rindex('\nstruct Pi_')] if '\nstruct Pi_' in s else s[:i]
H=H.replace('struct En_00e512d0 { u8 z[516];','struct En_00e512d0 { u32 a, b; Wd_00e512d0* w; u8 z[504];').replace('struct En_00e512d0 {','struct Wd_00e512d0; struct En_00e512d0 {',1)
for bd in ('En_00e512d0* a = m_16; En_00e512d0* b = m_20; Ev_00e512d0 e(0xffff, p, a, b, this, q); fn_00e3a318(a->w, e); fi(a, e); fi(b, e);','En_00e512d0* a = m_16; En_00e512d0* b = m_20; Ev_00e512d0 e(0xffff, q, a, b, this, p); fn_00e3a318(a->w, e); fi(a, e); fi(b, e);'):
  for m in ('En_00e512d0* m_16; En_00e512d0* m_20;',):
    J.append((H+'\nstruct CM_00e512d0 { u32 z[4]; %s void r(void* q, void* p); };\nvoid CM_00e512d0::r(void* q, void* p) { %s }\n'%(m,bd),bd[80:120]))
    J.append((J[-1][0].replace('r(void* q, void* p)','r(void* p, void* q)'),bd[80:120]+'x'))
sy='_ZN11CM_00e512d01rEPvS0_'; keep('00e512d0',sy,'hk3',run('00e512d0',sy,J,HF),J)
# 6
s=rd('sg_00ab3688').replace('00ab3688','00ab3594'); i=s.index('extern "C" { static int __attribute__((noinline)) stub_00ab2160') if 'stub_00ab2160(' in s else s.index('int f_00ab3594'); J=[]
i=s.index('int f_00ab3594')
for e in ('int r = s->m_616; if (s->m_612 - s->m_628 <= r) r = s->m_612 - s->m_628;','int r = s->m_616; int k = s->m_612 - s->m_628; if (k <= r) r = k;','int r = s->m_616 < s->m_612 - s->m_628 ? s->m_616 : s->m_612 - s->m_628;','int r = s->m_612 - s->m_628 > s->m_616 ? s->m_616 : s->m_612 - s->m_628;','int r = s->m_616; if (r >= s->m_612 - s->m_628) r = s->m_612 - s->m_628;'):
  for w in ('int f_00ab3594(int h) { Fh_00ab3594* s = fh(h, "StrGetLinearLeft"); if (s) { %s stub_00ab3540(h); return r; } return -1; }','int f_00ab3594(int h) { int q = -1; Fh_00ab3594* s = fh(h, "StrGetLinearLeft"); if (s) { %s stub_00ab3540(h); q = r; } return q; }','int f_00ab3594(int h) { Fh_00ab3594* s = fh(h, "StrGetLinearLeft"); if (!s) return -1; %s stub_00ab3540(h); return r; }'):
    J.append((s[:i]+w%e+'\n',(e[:40],w[20:50])))
keep('00ab3594','_Z10f_00ab3594i','u2',run('00ab3594','_Z10f_00ab3594i',J,['-O2']),J)
# 7
s=rd('hk3_00dcc80c').replace('00dcc80c','00dccf04'); J=[]
A='const Cd_00dccf04& a, const Cd_00dccf04& b, const In_00dccf04& i, Ou_00dccf04& o) { const Sh'
for bd in ('m_12->p(c, b, i, o); if (m_16)','m_12->p(c, b, i, o); Ag_00dccf04* g = m_16; if (g)'):
  x=s.replace(A,'const Cd_00dccf04& b, const Cd_00dccf04& a, const In_00dccf04& i, Ou_00dccf04& o) { const Sh').replace('m_12->p(c, b, i, o); if (m_16)',bd)
  if 'g =' in bd: x=x.replace('m_16->p(c, b','g->p(c, b')
  J.append((x,bd[20:]))
sy='_ZN11BA_00dccf041pERK11Cd_00dccf04S2_RK11In_00dccf04R11Ou_00dccf04'; keep('00dccf04',sy,'hk3',run('00dccf04',sy,J,HF),J)
