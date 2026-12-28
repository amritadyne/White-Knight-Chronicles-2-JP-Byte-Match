from hv1 import *; from cds import cds; import itertools
w=sys.argv[1]
if w=='b':
  s=open(S+'/hp/ke2b.cpp').read(); init('00feb868',s); J=[(s,'0')]
  x=re.search(r'(const Av& its = m_128;|Av\* const p_ = &m_128; const Av& its = \*p_;) ',s)
  z=s.replace(x[0],'')
  for n,a in enumerate(['SV t; ','const SV& e = ','SV t;']):
    J.append((z.replace(a,'const Av& its = m_128; '+a,1) if a in z else s,n))
  J.append((z.replace('its[','m_128['),'m')); J.append((z.replace('its[','at(').replace('at(i]','at(i)').replace('void f(SV* o);','void f(SV* o); const It& at(int i) const { const Av& a = m_128; return a[i]; }'),'at'))
  J.append((z.replace('for (int i = 0; i < m_16; i++) {','int i = 0; const Av& its = m_128; for (; i < m_16; i++) {'),'i'))
  ev(J,out='hp/ke3b'); r=open(S+'/hp/ke3b.cpp').read()
if w=='a':
  s=open(S+'/hp/ke2a.cpp').read(); init('00c8a870',s); J=[]
  i=s.index('static inline int le('); e=s.index('static inline float d4')
  AB=['vec_andc(vec_sub(a, b), (V4)sg)','(V4)vec_andc((U4)vec_sub(a, b), sg)','vec_andc(vec_sub(a, b), sf)','vec_andc(vec_sub(a, b), mk4)','ab_(vec_sub(a, b))']
  ON=['(U4)vec_splat_s32(-1)','(U4)vec_splat_s8(-1)','(U4)vec_splat_s16(-1)','on','ones()']
  F=['{ const V4 d = AB; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq(m, ON); }','{ const V4 d = AB; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq(ON, m); }','{ const U4 o = ON; const V4 d = AB; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq(m, o); }','{ const V4 d = AB; U4 m = (U4)vec_cmple(d, sp(t)); m = vec_or(mk[N], m); return vec_all_eq(m, ON); }','{ const V4 d = AB; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq((I4)m, (I4)ON); }','{ const V4 d = AB; U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[N], m); return vec_all_eq((V4)m, (V4)ON); }']
  P='extern const V4 sf; static const U4 on = {0xffffffff,0xffffffff,0xffffffff,0xffffffff}; static inline U4 ones() { return (U4)vec_splat_s32(-1); } static const U4 mkk = {0x80000000,0x80000000,0x80000000,0x80000000}; \n#define mk4 (V4)mkk\nstatic inline V4 ab_(V4 x) { return vec_andc(x, (V4)sg); }\n'
  for (a,ab),(o,on),(f,fn) in itertools.product(enumerate(AB),enumerate(ON),enumerate(F)):
    if f==5: pass
    g=fn.replace('AB',ab).replace('ON',on)
    J.append((s[:i]+P+'static inline int le(V4 a, V4 b, float t) '+g.replace('mk[N]','mk[14]')+'\nstatic inline int le4(V4 a, V4 b, float t) '+g.replace('mk[N]','mk[15]')+'\n'+s[e:],(a,o,f)))
  ev(J,out='hp/ke3a'); r=open(S+'/hp/ke3a.cpp').read()
if w=='c':
  s=open(S+'/hp/ke2c.cpp').read(); init('00decc38',s); i=s.index('{',s.index('void Lm::f'))+1; e=s.index('}\n// as'); J=[]
  A=['const float m = (b + a) * 0.5f, e = (b - a) * 0.5f;','hkV& ax = m_96[1]; hkV& p = m_96[0];']
  A2=['hkV& ax = m_96[1];','hkV& p = m_96[0];','hkV& p = m_96[0]; hkV& ax = m_96[1];','hkV* const M = m_96; hkV& ax = M[1]; hkV& p = M[0];']
  M=['const float m = (b + a) * 0.5f, e = (b - a) * 0.5f;','const float m = -((b + a) * 0.5f); const float e = (b - a) * 0.5f;','const float e = (b - a) * 0.5f; const float m = (b + a) * 0.5f;']
  En=['rot(p, q, p); m_96[2].q = crs(ax.q, p.q);','rot(p, q, p); (&p)[2].q = crs(ax.q, p.q);','rot(p, q, p); (&p)[2].q = crs((&p)[1].q, p.q);','{ const hkV& p2 = p; rot(p, q, p2); } (&p)[2].q = crs(ax.q, p.q);','rot(p, q, p); m_96[2].q = crs(m_96[1].q, m_96[0].q);']
  for (a,m),(b,x),(c,y) in itertools.product(enumerate(M),enumerate([A[1]]+A2),enumerate(En)):
    for o in range(3):
      sg='m' if a==1 else '-m'
      for k in range(2):
       ax='&ax' if 'ax =' in x else '&m_96[1]'; ac=['stub_aa(&q, %s, %s);'%(ax,sg),'float an = %s; stub_aa(&q, %s, an);'%(sg,ax)][k]
       yy=y if 'p = ' in x else y.replace('(&p)[2]','m_96[2]').replace('rot(p, q, p)','rot(m_96[0], q, m_96[0])').replace('(&p)[1]','m_96[1]').replace('p.q','m_96[0].q').replace('const hkV& p2 = p;','const hkV& p2 = m_96[0];').replace('rot(p,','rot(m_96[0],')
       yy=yy if 'ax =' in x else yy.replace('ax.q','m_96[1].q')
       B=[m+' '+x+' Qu q; '+ac,x+' '+m+' Qu q; '+ac,'Qu q; '+m+' '+x+' '+ac][o]
       J.append((s[:i]+B+' '+yy+' m_284 = e; '+s[e:],(a,b,c,o,k)))
  ev(J,out='hp/ke3c'); r=open(S+'/hp/ke3c.cpp').read()
raw(r,n=0,m=70)
