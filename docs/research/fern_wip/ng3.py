import sys,os,itertools,re
import nb7; from nb7 import *
F.clear()
from mam import main
m=0x30007FD844FF
cs=' '.join('case %d:'%(0x81+b) for b in range(46) if m>>b&1)
P=[]
isz=['static inline bool isz(u8 f) { switch (f) { %s return false; } return true; }\n'%cs,'static inline bool isz(u8 f) { switch (f) { %s return false; default: return true; } }\n'%cs,'static inline bool isz(u8 f) { bool z = true; switch (f) { %s z = false; } return z; }\n'%cs,'static inline bool isz(u8 f) { bool z; switch (f) { %s z = false; break; default: z = true; } return z; }\n'%cs]
sw=['switch (a) { case 0: if (z) r = 10; break; case 3: if (z) r = 11; break; case 4: r = z ? 10 : 8; break; case 5: r = z ? 12 : 8; break; }',
'switch (a) { case 0: r = z ? 10 : 7; break; case 3: r = z ? 11 : 7; break; case 4: r = z ? 10 : 8; break; case 5: r = z ? 12 : 8; break; default: r = 7; }',
'switch (a) { case 0: if (z) r = 10; break; case 3: if (z) r = 11; break; case 4: if (z) r = 10; else r = 8; break; case 5: if (z) r = 12; else r = 8; break; }',
'switch (a) { case 0: if (z) return R(10); break; case 3: if (z) return R(11); break; case 4: if (z) return R(10); return R(8); case 5: if (z) return R(12); return R(8); }']
P1=[]
for z in isz:
 for s in sw:
  for g1 in ('if (c && !b) { bool z = isz(f_); %s }','if (!c) return R(7); if (b) return R(7); bool z = isz(f_); %s','if (!c || b) return R(7); bool z = isz(f_); %s'):
   for rt,ret,R in (('u64','r & 15','((u64)%s & 15)'),('E','(E)r','(E)%s'),('u32','(u64)r & 15','%s'),('u64','r','%s')):
    b='u32 r = 7; '+g1%s+' return %s;'%ret
    b=re.sub(r'R\((\d+)\)',lambda m_:R%m_.group(1),b)
    P.append(SA+'typedef unsigned char u8; enum E { E7 = 7, E8, E9, E10, E11, E12 };\n'+z+'%s f(u8 a, u8 f_, bool b, bool c) { %s }'%(rt,b))
import re
if __name__=='__main__': pass
C('00b775dc','hhbb',*P)
if __name__=='__main__': main()
