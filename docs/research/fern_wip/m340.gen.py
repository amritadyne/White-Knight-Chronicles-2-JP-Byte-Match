import os,re
S=os.environ['S']; b=open(S+'/m339.body').read()
i=b.index("F('00c8f588'"); pre=b[:i]
RB={'A':'if (m_36 == 0) return m_4->al(m_176[r], cl); { void* a[4]; int k = m_36; if (k > 4) k = 4; m_4->ar(a, k, m_176[r], cl); for (int i = 1; i < k; i++) @L.put(a[i]); return a[0]; }',
'B':'if (m_36) { void* a[4]; int k = m_36; if (k > 4) k = 4; m_4->ar(a, k, m_176[r], cl); for (int i = 1; i < k; i++) @L.put(a[i]); return a[0]; } return m_4->al(m_176[r], cl);',
'C':'if (m_36) { void* a[4]; const int k = m_36 > 4 ? 4 : m_36; m_4->ar(a, k, m_176[r], cl); for (int i = 1; i < k; i++) @L.put(a[i]); return a[0]; } else return m_4->al(m_176[r], cl);'}
G={'g1':('if (l.m_0) return l.get(); ','l'),'g2':('Fe* p = l.m_0; if (p) { l.m_4--; l.m_0 = p->m_n; return p; } ','l'),'g3':('void* p = l.get(); if (p) return p; ','l'),'g4':('if (l.m_0) { Fe* p = l.m_0; l.m_4--; l.m_0 = p->m_n; return p; } ','l')}
bo=[]
for r in RB.values():
  for g,l in G.values():
    core='const int r = rw(n); Fl& l = m_40[r]; '+g+r.replace('@L',l)
    bo.append('if (n <= 8192) { '+core+' } return m_4->al(n, cl);')
    bo.append('if (n > 8192) return m_4->al(n, cl); '+core)
pre+="F('00c8f588','._ZN2Tm2a1Ei2Cl',TMC.replace('@{fi}void* re(int r, Cl cl) { @{re} } ','').replace('@{ax}','')+'void* Tm::a1(int n, Cl cl) { @{bo} }',bo="+repr(bo)+",pt=TO['pt']+['Fe* h = m_0; m_4++; p->m_n = h; m_0 = p;'],rw=TO['rw'])\n"
st=[x+' h->m_12 = q - p; ' for x in ['']]
# aligned: same body inlined through a1 returning
core2=[]
for r in RB.values():
  for g,l in G.values():
    core2.append('if (n <= 8192) { const int r = rw(n); Fl& l = m_40[r]; '+g+r.replace('@L',l)+' } return m_4->al(n, cl);')
    core2.append('if (n > 8192) return m_4->al(n, cl); const int r = rw(n); Fl& l = m_40[r]; '+g+r.replace('@L',l))
HDR="struct Hd { u32 m_0; int m_4, m_8, m_12; }; "
pre+="F('00c8fc00','._ZN2Tm2aaEii2Cl',TMC.replace('@{fi}void* re(int r, Cl cl) { @{re} } ','').replace('@{ax}','')+'inline void* Tm::a1(int n, Cl cl) { @{bo} } "+HDR+"void* Tm::aa(int al, int n, Cl cl) { const int s = al + n; char* p = (char*)a1(s + 16, cl); char* q = (char*)((u32)(p + al + 15) & -al); Hd* h = (Hd*)(q - 16); h->m_0 = 0x2345656; h->m_4 = s; h->m_8 = cl; h->m_12 = q - p; return q; }',bo="+repr(core2)+",pt=TO['pt'],rw=TO['rw'])\n"
pre+="F('00c8fe78','._ZN2Tm2abEi2Cl',TMC.replace('void* aa(','void* ab(int n, Cl cl); void* aa(').replace('@{fi}void* re(int r, Cl cl) { @{re} } ','').replace('@{ax}','')+'inline void* Tm::a1(int n, Cl cl) { @{bo} } "+HDR+"void* Tm::ab(int n, Cl cl) { @{b2} }',b2=['Hd* h = (Hd*)a1(n + 16, cl); h->m_8 = cl; h->m_4 = n; h->m_0 = 0x2345656; return h + 1;','Hd* h = (Hd*)a1(n + 16, cl); h->m_0 = 0x2345656; h->m_4 = n; h->m_8 = cl; return h + 1;','void* p = a1(n + 16, cl); Hd* h = (Hd*)p; h->m_0 = 0x2345656; h->m_4 = n; h->m_8 = cl; return (char*)p + 16;'],bo="+repr(core2)+",pt=TO['pt'],rw=TO['rw'])\n"
open(S+'/m340.body','w').write(pre)
