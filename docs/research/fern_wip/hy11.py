from hy4 import *
import re
def conv(s): 
  s=s.replace('struct Et { u32 m_0; };','typedef void* K; struct Et { K m_0; };')
  s=re.sub(r'\bu32 k, Et\* e','K k, Et* e',s); s=re.sub(r'\bu32 k, const Et','K k, const Et',s); s=s.replace('rem(int i, u32 k)','rem(int i, K k)').replace('const u32 o = e->m_0','const K o = e->m_0').replace('gf(u32 k)','gf(K k)')
  s=s.replace('int get(u32 k, u32 def) const __asm__','int get(K k, int df) const { return g_((u32)k, df); } int g_(u32 k, u32 def) const __asm__').replace('int fnd(u32 k) const __asm__','int fnd(K k) const { return f_((u32)k); } int f_(u32 k) const __asm__').replace('void ins(u32 k, u32 v) __asm__','void ins(K k, u32 v) { i_((u32)k, v); } void i_(u32 k, u32 v) __asm__')
  return s.replace('_ZN2Ow2stEjP2Et','_ZN2Ow2stEPvP2Et').replace('} else { m_12.sv(it, y); m_0[i] = m_0[j]; f = j; }','} else { m_12.sv(it, y); m_0[i].e = m_0[j].e; f = j; }')
c=conv(w); BC=conv(BODY)
B={'0':BC,'4':conv(B[4]),'6':conv(B[6])}
G='m_0[i].e = e; m_0[i].nx = f;'
gs={'0':G,'1':'Sl& s = m_0[i]; s.e = e; s.nx = f;','2':'m_0[i].nx = f; m_0[i].e = e;','3':'Sl s; s.e = e; s.nx = f; m_0[i] = s;','4':'Sl& s = m_0[i]; s.nx = f; s.e = e;'}
al='int al() { int k; if (m_24 == -1) { k = m_0.n; m_0.ex(); } else { k = m_24; m_24 = m_0[k].nx; } return k; }'
als={'0':al,'1':al.replace('m_0.ex();','m_0.ex2();'),'2':'int al() { if (m_24 == -1) { m_0.ex(); return m_0.n - 1; } const int k = m_24; m_24 = m_0[k].nx; return k; }','3':'int al() { int k = m_24; if (k == -1) { k = m_0.n; m_0.ex2(); } else m_24 = m_0[k].nx; return k; }','4':'int al() { int k; if (m_24 != -1) { k = m_24; m_24 = m_0[k].nx; } else { k = m_0.n; m_0.ex2(); } return k; }'}
V=[(a+b_+d,(BC,x),(G,g),(al,z)) for a,x in B.items() for b_,g in gs.items() for d,z in als.items()]
if __name__=='__main__': go('00cdb170',c,V,m=60)
