import itertools,re,os; S=os.environ['S']; import fl
s=open(S+'/u2/last_00a5c9c4.cpp').read(); V=[]
z0='v->m_104 = 0;'
for z in ('v->m_104.p.a = 0; v->m_104.p.b = 0;','v->m_104.p.b = 0; v->m_104.p.a = 0;','v->m_104.p.a = v->m_104.p.b = 0;','v->m_104.v = 0;'):
 for u in ('Pr p; u64 v;','volatile Pr p; u64 v;'):
  for a in ('__attribute__((packed, aligned(4))) ',''):
   for e in ('v->m_104.v','mk(v->m_104.p)'):
    for sg in ('const Vv* v_c','Vv* v_c'):
     v=s.replace(z0,z).replace('ua m_104;','Uu m_104;').replace('v->m_104);',e+');').replace('v->m_104)',e+')').replace('struct Vv {','union %sUu { %s }; struct Vv {'%(a,u if a else u.replace('u64','ua'))).replace('const Vv* v_c',sg).replace('mk(const Pr& p)','mk(const Pr& p) ' if 'vol' not in u else 'mk(const volatile Pr& p)')
     V.append(v)
fl.fl('00a5c9c4',V)
