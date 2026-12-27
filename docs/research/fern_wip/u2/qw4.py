exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools,re
s=open(S+'/keep/hj_00b47e14.cpp').read(); h=s[s.index('#include "wkc2.h"')+18:s.index('void f(')]; b=s[s.index('{',s.index('void f('))+1:s.rindex('}')]
C=['d.m_29 = s->m_36;','d.m_28 = s->m_37;','d.m_16 = s->m_28;','d.m_20 = s->m_32;']
k=re.findall(r'd\.m_12 = [^;]*;',b)[0]
b0=b
for c in C: b0=b0.replace(c,'',1)
O=[]
for p in itertools.permutations(C):
  O.append((h,b0.replace('De d;','De d; '+' '.join(p),1)))
  O.append((h,b0.replace('De d;','De d; '+' '.join(p),1).replace('d.m_24 = s->m_8; d.m_26 = s->m_12;','d.m_26 = s->m_12; d.m_24 = s->m_8;')))
  O.append((h.replace('u32 m_28, m_32; u8 m_36','volatile u32 m_28, m_32; volatile u8 m_36'),b0.replace('De d;','De d; '+' '.join(p),1)))
A('00b47e14','Sf* s','P2Sf',O,'void',900)
O=[]
for mt in ('volatile u32','u32'):
 for rt in ('u32','int','u8'):
  for vt in ('u32','int'):
   for sw in ('switch (v) { case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; default: return 1; }','u32 r = 1; switch (v) { case 2: r = 2; break; case 3: r = 3; break; case 4: r = 4; break; case 5: r = 5; break; } return r;'):
    for on in ('volatile u32','u32'):
     h='struct Tx { char z[36]; %s m_36, m_40, m_44; char y[8]; %s m_56, m_60, m_64; };\nstatic inline %s mp(%s v) { %s }\n'%(mt,on,rt,vt,sw)
     for p in itertools.permutations(('t->m_36 = a;','t->m_40 = b;','t->m_44 = c;')):
      O.append((h,' '.join(p)+' t->m_56 = mp(t->m_36); t->m_60 = mp(t->m_40); t->m_64 = mp(t->m_44);'))
     O.append((h,'t->m_36 = a; u32 x = mp(t->m_36); t->m_44 = c; t->m_40 = b; t->m_56 = x; t->m_60 = mp(t->m_40); t->m_64 = mp(t->m_44);'))
     O.append((h,'t->m_44 = c; t->m_40 = b; t->m_36 = a; t->m_56 = mp(t->m_36); t->m_60 = mp(t->m_40); t->m_64 = mp(t->m_44);'))
A('00b48040','Tx* t, u32 a, u32 b, u32 c','P2Txjjj',O,'void',800)
