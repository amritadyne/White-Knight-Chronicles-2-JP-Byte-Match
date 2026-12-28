from hy4 import *
# predictors: hint style variants
def st(b): return A+b+' }'
O1='const u32 o = e->m_0; '
IN=['if (o == k) return; m_20.rem(i, o); break;','if (o != k) { m_20.rem(i, o); break; } return;']
T1=' if (k) m_20.add(k, e); e->m_0 = k;'
B=[]
lps={'w':'int i = m_20.m_12.get(o, -1); while (i != -1) { const Sl& s = m_20.m_0[i]; if (s.e == e) { %s } i = s.nx; }',
'w2':'int i = m_20.gf(o); while (i != -1) { if (e == m_20.gv(i)) { %s } i = m_20.nx(i); }',
'f':'for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) { if (e == m_20.gv(i)) { %s } }',
'd':'int i = m_20.gf(o); if (i != -1) do { if (m_20.gv(i) == e) { %s } i = m_20.nx(i); } while (i != -1);'}
for ln,l in lps.items():
  for ii,x in enumerate(IN):
    B.append((ln+str(ii),st(O1+'if (o) { %s }'%(l%x)+T1)))
    B.append((ln+str(ii)+'g',st(O1+'if (o != 0) { %s }'%(l%(x.replace('break;','goto D;')))+' D:'+T1)))
fn='bool rm(u32 o, u32 k, Et* e) { %s return true; }\n int al() {'
for ln,l in lps.items():
  x='if (o == k) return false; rem(i, o); return true;'
  B.append((ln+'fn',st(O1+'if (o) { if (!m_20.rm(o, k, e)) return; }'+T1),('int al() {',fn%((l%x).replace('m_20.','')))))
V=[]
for n,x,*r in B:
  for q,ps in {'':[],'E':[('m_24 == -1','m_24 != -1'),('{ k = m_0.n; m_0.ex(); } else { k = m_24; m_24 = m_0[k].nx; }','{ k = m_24; m_24 = m_0[k].nx; } else { k = m_0.n; m_0.ex(); }')]}.items(): V.append((n+q,(BODY,x),*r,*ps))
s=go('00cdb170',w,V,m=0,sh=0); print(' | '.join(O_(s)))
