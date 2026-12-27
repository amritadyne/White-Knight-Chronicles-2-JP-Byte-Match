exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools,re
O=[]
for mt in ('volatile u32','volatile int'):
 for rt in ('u32','int'):
  for vt in ('u32','int'):
   for sw in ('switch (v) { case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; default: return 1; }','u32 r = 1; switch (v) { case 2: r = 2; break; case 3: r = 3; break; case 4: r = 4; break; case 5: r = 5; break; } return r;'):
    for on in ('volatile u32','u32'):
     h='struct Tx { char z[36]; %s m_36, m_40, m_44; char y[8]; %s m_56, m_60, m_64; };\nstatic inline %s mp(%s v) { %s }\n'%(mt,on,rt,vt,sw)
     for pre in ('t->m_36 = a; u32 x = t->m_36; t->m_44 = c; t->m_40 = b;',):
      O.append((h,pre+' t->m_56 = mp(x); t->m_60 = mp(t->m_40); t->m_64 = mp(t->m_44);'))
      O.append((h,pre+' x = mp(x); u32 y = t->m_40; t->m_56 = x; y = mp(y); u32 z = t->m_44; t->m_60 = y; t->m_64 = mp(z);'))
      O.append((h,pre+' x = mp(x); u32 y = t->m_40; t->m_56 = x; t->m_60 = mp(y); t->m_64 = mp(t->m_44);'))
      O.append((h,pre+' u32 x1 = mp(x); u32 y = t->m_40; t->m_56 = x1; u32 y1 = mp(y); u32 z = t->m_44; t->m_60 = y1; t->m_64 = mp(z);'))
A('00b48040','Tx* t, u32 a, u32 b, u32 c','P2Txjjj',O,'void',800)
s=open(S+'/keep/hj_00b47e14.cpp').read(); h=s[s.index('#include "wkc2.h"')+18:s.index('void f(')]; b=s[s.index('{',s.index('void f('))+1:s.rindex('}')]
print(b)
O=[]
C=['d.m_29 = s->m_36;','d.m_28 = s->m_37;','d.m_16 = s->m_28;','d.m_20 = s->m_32;']
for c in C: b=b.replace(c,'',1)
D0='u32 m_16, m_20; u16 m_24, m_26; u8 m_28, m_29;'; assert D0 in h
S0=re.search(r'(volatile )?u32 m_28, m_32; (volatile )?u8 m_36, m_37;',h)[0]
for p in itertools.permutations(C):
 for dv in (D0,'volatile u32 m_16, m_20; u16 m_24, m_26; volatile u8 m_28, m_29;','u32 m_16, m_20; u16 m_24, m_26; volatile u8 m_28, m_29;','volatile u32 m_16, m_20; u16 m_24, m_26; u8 m_28, m_29;'):
  for sv in ('u32 m_28, m_32; u8 m_36, m_37;','volatile u32 m_28, m_32; volatile u8 m_36, m_37;','u32 m_28, m_32; volatile u8 m_36, m_37;','volatile u32 m_28, m_32; u8 m_36, m_37;'):
   O.append((h.replace(D0,dv).replace(S0,sv),b.replace('De d;','De d; '+' '.join(p),1)))
A('00b47e14','Sf* s','P2Sf',O,'void',900)
