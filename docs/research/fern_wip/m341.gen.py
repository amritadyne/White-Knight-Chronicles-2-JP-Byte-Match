import os,re
S=os.environ['S']; b=open(S+'/m339.body').read()
i=b.index("F('00c8f588'"); pre=b[:i]
RP={'A':'{ T a[4]; int k = m_36; if (k > 4) k = 4; m_4->ar((void**)a, k, m_176[r], cl); for (int i = 1; i < k; i++) l.put(a[i]); p = a[0]; }'}
el='if (m_36 == 0) p = (T)m_4->al(m_176[r], cl); else '+RP['A']
el2='if (m_36) '+RP['A']+' else p = (T)m_4->al(m_176[r], cl);'
def core(T,e,decl):
    n={'Fe*':'p->m_n','void*':'((Fe*)p)->m_n'}[T]
    d=T+' p = l.m_0;' if decl else 'p = l.m_0;'
    return 'const int r = rw(n); Fl& l = m_40[r]; '+d+' if (p) { l.m_4--; l.m_0 = '+n+'; } else { '+e.replace('T a[4]',T+' a[4]').replace('(T)','('+T+')')+' }'
bo=[]
for T in ('Fe*','void*'):
  for e in (el,el2):
    bo+=['if (n <= 8192) { '+core(T,e,1)+' return p; } return m_4->al(n, cl);',
         'if (n > 8192) return m_4->al(n, cl); '+core(T,e,1)+' return p;',
         T+' p; if (n <= 8192) { '+core(T,e,0)+' } else p = ('+T+')m_4->al(n, cl); return p;',
         T+' p; if (n > 8192) p = ('+T+')m_4->al(n, cl); else { '+core(T,e,0)+' } return p;']
TT="TMC.replace('@{fi}void* re(int r, Cl cl) { @{re} } ','').replace('@{ax}','')"
pre+="F('00c8f588','._ZN2Tm2a1Ei2Cl',"+TT+"+'void* Tm::a1(int n, Cl cl) { @{bo} }',bo="+repr(bo)+",pt=TO['pt'],rw=TO['rw'])\n"
HDR="struct Hd { u32 m_0; int m_4, m_8, m_12; }; "
al=[]; fe=[]
import itertools
hs=['h->m_0 = 0x2345656;','h->m_4 = n;','h->m_8 = cl;']
for x in bo:
    if 'return p; }' in x or x.startswith('if (n > 8192) return'): continue
    y=x.replace('return p;','').replace('int n = ','int n = ').replace('rw(n)','rw(t)').replace('n <= 8192','t <= 8192').replace('n > 8192','t > 8192').replace('al(n, cl)','al(t, cl)')
    for t in ('const int t = n + 16; ',):
        fe.append(t+y+' Hd* h = (Hd*)p; @{hs} return h + 1;'); fe.append(t+y+' Hd* h = (Hd*)p; @{hs} return (char*)p + 16;')
    al.append('const int s = a_ + n; const int t = s + 16; '+y+' char* q = (char*)(((u32)p + (a_ + 15)) & -a_); Hd* h = (Hd*)(q - 16); h->m_12 = q - (char*)p; h->m_0 = 0x2345656; h->m_4 = s; h->m_8 = cl; return q;')
pre+="F('00c8fc00','._ZN2Tm2aaEii2Cl',"+TT+"+'"+HDR+"void* Tm::aa(int a_, int n, Cl cl) { @{bo} }',bo="+repr(al)+",pt=TO['pt'],rw=TO['rw'])\n"
pre+="F('00c8fe78','._ZN2Tm2abEi2Cl',"+TT+".replace('void* aa(','void* ab(int n, Cl cl); void* aa(')+'"+HDR+"void* Tm::ab(int n, Cl cl) { @{bo} }',bo="+repr(fe)+",pt=TO['pt'],rw=TO['rw'],hs="+repr([' '.join(p) for p in itertools.permutations(hs)])+")\n"
open(S+'/m341.body','w').write(pre)
